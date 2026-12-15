#!/bin/bash
# selftest-sec-index-turbo.sh — logic tests for sec-index-turbo.py
#
# Covers the 2026-09-15 DECK turbo failure modes:
#   1. engage promotes tagged tickets to priority 0 (queue jump) and revert
#      restores the original priority
#   2. engage sweeps .processing fully: matching untagged -> Haiku copy
#      (burn cap), everything else -> faithful requeue (no orphans on bounce)
#   3. the watchdog stall clock is claim-gated: tagged tickets waiting behind
#      a backlog is NOT a stall
#   4. a real stall (claimed, then no progress) reverts AND requeues the
#      stuck in-flight ticket untagged
#
# Uses a tmp queue root and a nonsense pgrep pattern so it never touches the
# real queue or the production sec-indexer worker. It DOES use the global
# turbo-state.json / marker / log paths, so it refuses to run while a real
# turbo job is engaged.
set -u
TURBO=/home/workspace/clarion/scripts/sec-index-turbo.py
STATE=/home/workspace/clarion/turbo-state.json
LOG=/home/workspace/clarion/scripts/sec-turbo.log
PY=/usr/local/bin/python
HAIKU="byok:<CLAUDE_HAIKU_ID>"

export TURBO_WORKER_PGREP="no-such-process-selftest"
export TURBO_CHECK_INTERVAL_S=1

if [ -f "$STATE" ]; then
  echo "ABORT: turbo-state.json exists — a real turbo job may be engaged. Not running selftest."
  exit 2
fi

ROOT=$(mktemp -d /tmp/turbo-selftest.XXXXXX)
trap 'rm -rf "$ROOT"; rm -f "$STATE"' EXIT
FAILS=0

mk_ticket() {  # mk_ticket <dir> <id> <ticker> <form> <priority>
  $PY - "$1" "$2" "$3" "$4" "$5" <<'EOF'
import json, sys
d, tid, ticker, form, prio = sys.argv[1:6]
json.dump({"id": tid, "ticker": ticker, "form": form,
           "accession": f"0000000000-26-{tid[-4:].zfill(6)}",
           "priority": int(prio), "model": None, "force": False},
          open(f"{d}/{tid}.json", "w"), indent=2)
EOF
}

field() {  # field <file> <key>
  $PY -c "import json,sys; print(json.load(open(sys.argv[1])).get(sys.argv[2]))" "$1" "$2"
}

check() {  # check <desc> <got> <want>
  if [ "$2" = "$3" ]; then echo "  ok: $1"; else echo "  FAIL: $1 (got '$2', want '$3')"; FAILS=$((FAILS+1)); fi
}

echo "== test 1: promotion + revert restores priority =="
mk_ticket "$ROOT" deck0001 DECK 10-Q 1
mk_ticket "$ROOT" ibm00001 IBM "DEF 14A" 2
$PY "$TURBO" engage --tickers DECK --no-preempt --no-watchdog --root "$ROOT" --label selftest1 >/dev/null || { echo "  FAIL: engage rc"; FAILS=$((FAILS+1)); }
check "tagged model"        "$(field "$ROOT/deck0001.json" model)"    "$HAIKU"
check "tagged priority 0"   "$(field "$ROOT/deck0001.json" priority)" "0"
check "untagged untouched"  "$(field "$ROOT/ibm00001.json" priority)" "2"
check "orig_priority saved" "$($PY -c "import json;print(json.load(open('$STATE'))['orig_priority']['deck0001'])")" "1"
check "tickers recorded"    "$($PY -c "import json;print(json.load(open('$STATE'))['tagged_tickers'])")" "['DECK']"
$PY "$TURBO" revert --reason selftest1 >/dev/null
check "revert model"        "$(field "$ROOT/deck0001.json" model)"    "None"
check "revert priority"     "$(field "$ROOT/deck0001.json" priority)" "1"
check "state removed"       "$([ -f "$STATE" ] && echo yes || echo no)" "no"
rm -f "$ROOT"/*.json

echo "== test 2: engage sweeps .processing (preempt match, requeue rest) =="
mkdir -p "$ROOT/.processing"
mk_ticket "$ROOT" deck0002 DECK 10-K 1
mk_ticket "$ROOT/.processing" deck0003 DECK 8-K 2
mk_ticket "$ROOT/.processing" ibm00002 IBM "DEF 14A" 2
$PY "$TURBO" engage --tickers DECK --no-watchdog --root "$ROOT" --label selftest2 >/dev/null || { echo "  FAIL: engage rc"; FAILS=$((FAILS+1)); }
check "processing swept"    "$(ls "$ROOT/.processing" | wc -l | tr -d ' ')" "0"
check "match parked"        "$(field "$ROOT/.orphaned/deck0003.json" preempted_to | wc -c | tr -d ' ' | awk '{print ($1>4)?"yes":"no"}')" "yes"
check "other parked"        "$(field "$ROOT/.orphaned/ibm00002.json" requeued_to | wc -c | tr -d ' ' | awk '{print ($1>4)?"yes":"no"}')" "yes"
DECK_COPY="$ROOT/$(field "$ROOT/.orphaned/deck0003.json" preempted_to).json"
IBM_COPY="$ROOT/$(field "$ROOT/.orphaned/ibm00002.json" requeued_to).json"
check "haiku copy model"    "$(field "$DECK_COPY" model)"    "$HAIKU"
check "haiku copy priority" "$(field "$DECK_COPY" priority)" "0"
check "faithful copy model" "$(field "$IBM_COPY" model)"     "None"
check "faithful copy prio"  "$(field "$IBM_COPY" priority)"  "2"
check "burn cap = 2"        "$($PY -c "import json;print(json.load(open('$STATE'))['tagged_count'])")" "2"
$PY "$TURBO" revert --reason selftest2 >/dev/null
rm -rf "$ROOT"/*.json "$ROOT/.orphaned" "$ROOT/.processing"

echo "== test 3: watchdog stall clock is claim-gated =="
mkdir -p "$ROOT/.processing"
mk_ticket "$ROOT" deck0004 DECK 10-Q 1
mk_ticket "$ROOT" deck0005 DECK 10-Q 1
$PY "$TURBO" engage --tickers DECK --no-preempt --root "$ROOT" --label selftest3 >/dev/null
sleep 5
check "survives waiting > STALL_CHECKS intervals" "$([ -f "$STATE" ] && echo yes || echo no)" "yes"
check "logged waiting" "$(tail -6 "$LOG" | grep -c "no tagged ticket claimed yet" | awk '{print ($1>0)?"yes":"no"}')" "yes"
mv "$ROOT/deck0004.json" "$ROOT/.processing/"
sleep 2
check "stall clock armed on claim" "$(tail -4 "$LOG" | grep -c "stall clock armed" | awk '{print ($1>0)?"yes":"no"}')" "yes"
rm -f "$ROOT/.processing/deck0004.json" "$ROOT/deck0005.json"
sleep 3
check "auto-revert on completion" "$([ -f "$STATE" ] && echo yes || echo no)" "no"
check "logged completion" "$(tail -4 "$LOG" | grep -c "all tagged tickets completed" | awk '{print ($1>0)?"yes":"no"}')" "yes"
rm -rf "$ROOT"/*.json "$ROOT/.processing"

echo "== test 4: real stall kills + requeues in-flight untagged =="
mkdir -p "$ROOT/.processing"
mk_ticket "$ROOT" deck0006 DECK 10-K 1
$PY "$TURBO" engage --tickers DECK --no-preempt --root "$ROOT" --label selftest4 >/dev/null
mv "$ROOT/deck0006.json" "$ROOT/.processing/"
sleep 9
check "reverted on stall" "$([ -f "$STATE" ] && echo yes || echo no)" "no"
check "logged stall" "$(tail -8 "$LOG" | grep -c "stalled — Haiku claimed work" | awk '{print ($1>0)?"yes":"no"}')" "yes"
check "stuck ticket parked" "$([ -f "$ROOT/.orphaned/deck0006.json" ] && echo yes || echo no)" "yes"
REQ="$ROOT/$(field "$ROOT/.orphaned/deck0006.json" requeued_to).json"
check "requeued untagged"  "$(field "$REQ" model)"    "None"
check "priority restored"  "$(field "$REQ" priority)" "1"

echo
if [ "$FAILS" -eq 0 ]; then echo "SELFTEST PASS"; exit 0; else echo "SELFTEST FAIL ($FAILS)"; exit 1; fi
