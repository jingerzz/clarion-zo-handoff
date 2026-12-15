#!/usr/local/bin/python
"""sec-index-turbo.py — run a bounded SEC indexing job on Claude Code Haiku (BYOK).

Default indexing model is local Ollama (zero cost). This script is the ONLY
sanctioned way to point bulk indexing at a paid Claude Code model, and it
exists because a 2026-07 Haiku run looped on a bug and burned a full week of
Claude Max quota without finishing the backlog.

Restart-free design (2026-09-09): engage does NOT touch config.json. It tags
specific pending queue tickets with the Haiku model id. The worker resolves
the model per ticket (indexer/main.py: req.get("model") or default_model), and
ZoClient routes per call ("ollama:" -> local daemon, else Zo API), so Haiku
tickets and Ollama tickets drain side by side in one process. Guardrails:

  * engage requires an explicit human go-ahead (the agent must ask the operator first)
  * hard structural burn cap: Haiku is only ever spent on the exact tickets
    tagged at engage time — a runaway loop cannot spend beyond that set
  * QUEUE PROMOTION (2026-09-16): tagging alone is a no-op behind a backlog —
    list_pending orders by (priority, mtime) and the worker iterates a full
    snapshot before re-listing, so on 2026-09-15 the DECK turbo job sat
    behind ~28 IBM tickets until the watchdog misread the wait as a stall.
    engage now sets priority 0 on tagged tickets (real tiers are 1-4) and
    bounces the worker so a fresh snapshot picks them up first.
  * a watchdog auto-UNTAGS the remaining tickets on: all tagged tickets
    completed (done), no progress for 3 consecutive checks AFTER the first
    tagged ticket has been claimed (the burn scenario), wall-clock cap hit,
    or repeated monitoring failures — fail-safe direction is always Ollama.
    The stall clock is claim-gated (2026-09-16): "tagged tickets waiting in
    line" is not a stall, only "Haiku claimed work and stopped finishing" is.
    On a stall revert the watchdog also parks the stuck in-flight tagged
    ticket and re-enqueues it untagged, so the burner is actually stopped.
  * untagging is a file edit on pending tickets — instant, no restart
  * tag/untag is race-safe: the ticket is renamed to a dot-prefixed hold name
    (invisible to the worker) during the edit; if the worker claims it first,
    we skip it. mtime is restored so FIFO order within a tier is preserved.
  * PREEMPTION (2026-09-09, per the operator: "when I ask for turbo, don't let Ollama
    keep running"): by default engage stops the worker and sweeps .processing:
    a matching ticket running on the default (Ollama) model is parked to
    .orphaned/ (audit trail) and re-enqueued as a Haiku-tagged copy under a
    new id (counted in the burn cap). The sweep parks and faithfully
    re-enqueues EVERY other in-flight ticket too (2026-09-16): the worker has
    no .processing recovery, so bouncing it with anything still claimed would
    orphan that ticket forever. Sweep order is stop-worker-first — parking
    while the worker lives races its next claim. Partial output from a killed
    job is overwritten idempotently when the copy re-runs. Opt out with
    --no-preempt (no bounce either: promotion then only takes effect at the
    worker's next natural queue re-list, i.e. after the current snapshot).
    Never re-tags a ticket already on a paid model.

Usage:
  sec-index-turbo.py engage [--tickers A,B,C] [--forms 10-K,10-Q] [--hours 4] [--label "reason"] [--no-preempt]
  sec-index-turbo.py status
  sec-index-turbo.py revert [--reason "manual"]
  sec-index-turbo.py watchdog        (internal; spawned by engage via nohup)

engage with no filter tags ALL pending tickets. It prints the tagged count —
that count is the maximum number of filings Haiku can ever bill for.
"""

import argparse
import json
import os
import signal
import subprocess
import sys
import time
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

CLARION = Path("/home/workspace/clarion")
CONFIG = CLARION / "config.json"
STATE = CLARION / "turbo-state.json"
LOG = CLARION / "scripts" / "sec-turbo.log"
MARKER = CLARION / "turbo-progress.marker"
SEC_DIR = CLARION / "sec"
DEFAULT_QUEUE_ROOT = CLARION / "queue"
PYTHON = "/usr/local/bin/python"

HAIKU = "byok:<CLAUDE_HAIKU_ID>"

# Ahead of every real tier (queue.py: P1..P4). list_pending sorts (priority, mtime).
PROMOTED_PRIORITY = 0

CHECK_INTERVAL_S = float(os.environ.get("TURBO_CHECK_INTERVAL_S", "600"))
# Overridable so the selftest can't SIGTERM the production worker.
WORKER_PGREP = os.environ.get("TURBO_WORKER_PGREP", "sec-indexer")
STALL_CHECKS = 3
MONITOR_FAIL_LIMIT = 3


def log(msg: str) -> None:
    line = f"{datetime.now(timezone.utc).isoformat()} {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def read_json(path: Path):
    return json.loads(path.read_text())


def _norm_form(form: str) -> str:
    f = (form or "").strip().upper()
    if f.endswith("/A"):
        f = f[:-2].rstrip()
    if f.startswith("FORM "):
        f = f[5:].lstrip()
    return f


def pending_files(root: Path) -> list[Path]:
    if not root.exists():
        return []
    return [
        p for p in root.iterdir()
        if p.is_file() and p.suffix == ".json" and not p.name.startswith(".")
    ]


def edit_ticket(path: Path, mutate) -> bool:
    """Atomically edit a pending ticket without racing the worker.

    Renames the ticket to a dot-prefixed hold name (which list_pending skips),
    applies ``mutate(dict)``, restores mtime so FIFO order is preserved, and
    renames it back. Returns False if the worker claimed the ticket first.
    """
    hold = path.parent / f".turbo-hold-{path.name}"
    try:
        st = path.stat()
        path.rename(hold)
    except FileNotFoundError:
        return False
    try:
        d = json.loads(hold.read_text())
        mutate(d)
        hold.write_text(json.dumps(d, indent=2))
        os.utime(hold, (st.st_atime, st.st_mtime))
    finally:
        hold.rename(path)
    return True


def remaining_tagged(state: dict, root: Path) -> tuple[list[str], list[str], bool]:
    """Tagged-set IDs still live, split by location. (pending, processing, ok)."""
    try:
        ids = set(state["tagged_ids"])
        pend, proc = [], []
        for tid in sorted(ids):
            if (root / f"{tid}.json").exists():
                pend.append(tid)
            elif (root / ".processing" / f"{tid}.json").exists():
                proc.append(tid)
        return pend, proc, True
    except Exception as e:  # noqa: BLE001 — monitor failure -> fail safe
        log(f"monitor failure: {e}")
        return [], [], False


def new_files_since_marker(tickers=None) -> bool:
    """True if the sec tree grew since last check, scoped to ``tickers`` dirs.

    Scoping matters once the stall clock is claim-gated: unscoped, parallel
    untagged Ollama work writing files would mask a stuck Haiku job.
    """
    if not MARKER.exists():
        MARKER.touch()
        return True
    if tickers:
        roots = [SEC_DIR / t for t in sorted(set(tickers)) if (SEC_DIR / t).exists()]
    else:
        roots = [SEC_DIR]
    grew = False
    if roots:
        try:
            out = subprocess.run(
                ["find", *[str(r) for r in roots], "-type", "f", "-newer", str(MARKER)],
                capture_output=True, text=True, timeout=120,
            )
            grew = bool(out.stdout.strip())
        except Exception:
            grew = False
    MARKER.touch()
    return grew


def _restore_priority(d: dict, tid: str, orig: dict) -> None:
    if d.get("priority") == PROMOTED_PRIORITY:
        if tid in orig:
            d["priority"] = orig[tid]
        else:
            # list_pending re-derives a missing priority from the form
            d.pop("priority", None)


def untag_remaining(state: dict, root: Path) -> int:
    """Strip tag + promotion from tagged tickets still pending. Returns count."""
    orig = state.get("orig_priority", {})
    n = 0
    for tid in state.get("tagged_ids", []):
        p = root / f"{tid}.json"
        if not p.exists():
            continue

        def strip(d, tid=tid):
            if d.get("model") == HAIKU:
                d["model"] = None
            _restore_priority(d, tid, orig)

        if edit_ticket(p, strip):
            n += 1
    return n


def worker_pids() -> set[int]:
    try:
        out = subprocess.run(
            ["pgrep", "-f", WORKER_PGREP],
            capture_output=True, text=True, timeout=10,
        )
        return {int(x) for x in out.stdout.split() if x.strip().isdigit()} - {os.getpid()}
    except Exception:
        return set()


def stop_worker() -> set[int]:
    """SIGTERM the worker and wait until the old pids are actually gone.

    Returns the killed pid set (empty if none found — then any .processing
    files are already dead orphans and sweeping them is simply correct).
    Callers must sweep .processing only AFTER this returns: parking while the
    worker lives races its next claim, and a ticket claimed after the sweep
    dies orphaned with the SIGTERM — the exact hole the old preempt-then-kill
    order had.
    """
    pids = worker_pids()
    if not pids:
        log("worker-stop: no sec-indexer process found (idle service or dead worker)")
        return set()
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    log(f"worker-stop: SIGTERMed pid(s) {sorted(pids)}; waiting for exit")
    deadline = time.time() + 20
    while time.time() < deadline:
        if not (worker_pids() & pids):
            log("worker-stop: old worker exited")
            return pids
        time.sleep(1)
    log("worker-stop: old worker still alive after 20s — sweeping anyway (best effort)")
    return pids


def wait_worker_back(old_pids: set[int]) -> bool:
    """Wait for the supervisor to restart the worker (fresh pid set)."""
    deadline = time.time() + 30
    while time.time() < deadline:
        time.sleep(3)
        fresh = worker_pids()
        if fresh and not (fresh & old_pids):
            log(f"worker-back: restarted (pid(s) {sorted(fresh)})")
            return True
    log("worker-back: worker not back within 30s — restart the sec-indexer service manually")
    return False


def _park_and_requeue(root: Path, p: Path, d: dict, transform, audit_key: str):
    """Park one .processing ticket to .orphaned/ and re-enqueue a copy.

    The live copy gets a fresh id and ``transform(dict)`` applied; its mtime
    is restored so it keeps its FIFO slot within its tier. The parked copy
    carries ``{audit_key: new_id}``. Live tickets must contain ONLY
    IndexRequest fields — queue.list_pending does IndexRequest(**d) and
    silently skips tickets with unknown keys, so the audit trail lives in the
    parked copy exclusively. Returns an info dict, or None if the file
    vanished (worker finished it between scan and park).
    """
    new_id = uuid.uuid4().hex[:12]
    st = p.stat()
    nd = dict(d)
    nd["id"] = new_id
    transform(nd)
    d[audit_key] = new_id
    try:
        p.unlink()
    except FileNotFoundError:
        return None
    orph = root / ".orphaned"
    orph.mkdir(parents=True, exist_ok=True)
    (orph / p.name).write_text(json.dumps(d, indent=2))
    dest = root / f"{new_id}.json"
    dest.write_text(json.dumps(nd, indent=2))
    os.utime(dest, (st.st_atime, st.st_mtime))
    return {
        "new_id": new_id, "old_id": p.stem,
        "ticker": d.get("ticker"), "form": d.get("form"),
        "accession": d.get("accession"),
    }


def sweep_processing(root: Path, tickers, forms, orig_priority: dict):
    """Requeue EVERY .processing ticket after a worker stop. Call only then.

    Matching untagged tickets come back Haiku-tagged at promoted priority
    (returned as ``preempted`` — they join the burn cap). Everything else
    comes back unchanged (``requeued``): the worker has no .processing
    recovery, so any ticket left behind before a bounce would be orphaned
    forever. Small caveat: if the supervisor restarts the worker fast enough
    to claim a fresh ticket mid-sweep, that ticket gets requeued as a
    duplicate — harmless, the copy sees is_indexed and skips.
    """
    proc_dir = root / ".processing"
    if not proc_dir.exists():
        return [], []
    preempted, requeued = [], []
    for p in sorted(proc_dir.glob("*.json")):
        try:
            d = json.loads(p.read_text())
        except json.JSONDecodeError:
            log(f"sweep: {p.name} unreadable — leaving in place")
            continue
        matching = (
            (not tickers or d.get("ticker", "").upper() in tickers)
            and (not forms or _norm_form(d.get("form", "")) in forms)
            and not d.get("model")
        )
        if matching:
            def to_haiku(nd):
                nd["model"] = HAIKU
                nd["priority"] = PROMOTED_PRIORITY

            info = _park_and_requeue(root, p, d, to_haiku, "preempted_to")
            if info:
                if "priority" in d:
                    orig_priority[info["new_id"]] = d["priority"]
                preempted.append(info)
                log(f"sweep: preempt {d.get('ticker')}/{d.get('form')} ({p.stem}) -> {info['new_id']} on Haiku")
        else:
            info = _park_and_requeue(root, p, d, lambda nd: None, "requeued_to")
            if info:
                requeued.append(info)
                log(f"sweep: requeue {d.get('ticker')}/{d.get('form')} ({p.stem}) -> {info['new_id']} unchanged")
    return preempted, requeued


def cmd_engage(args) -> int:
    root = Path(args.root)
    if STATE.exists():
        print("ERROR: turbo already engaged (clarion/turbo-state.json exists). Run status or revert.")
        return 1
    try:
        cfg = read_json(CONFIG)
        if cfg.get("indexing_model", "").startswith("byok:"):
            print(f"ERROR: default indexing_model is already a paid model ({cfg['indexing_model']}). Fix config first.")
            return 1
    except FileNotFoundError:
        pass

    tickers = {t.strip().upper() for t in args.tickers.split(",") if t.strip()} if args.tickers else None
    forms = {_norm_form(f) for f in args.forms.split(",") if f.strip()} if args.forms else None

    candidates = []
    for p in pending_files(root):
        try:
            d = json.loads(p.read_text())
        except json.JSONDecodeError:
            continue
        if tickers and d.get("ticker", "").upper() not in tickers:
            continue
        if forms and _norm_form(d.get("form", "")) not in forms:
            continue
        if d.get("model"):
            continue
        candidates.append((p, d))

    orig_priority: dict[str, int] = {}
    tagged = []
    tagged_tickers = set()
    for p, d in candidates:
        def tag(t, stem=p.stem):
            t["model"] = HAIKU
            if "priority" in t:
                orig_priority[stem] = t["priority"]
            t["priority"] = PROMOTED_PRIORITY

        if edit_ticket(p, tag):
            tagged.append(p.stem)
            tagged_tickers.add(d.get("ticker", "").upper())

    # In-flight handling + bounce. Both are needed for promotion to take
    # effect now: the worker iterates a stale list_pending snapshot, so
    # without a bounce the tagged tickets wait behind whatever that snapshot
    # already ordered ahead of them.
    preempted, requeued = [], []
    stopped: set[int] = set()
    if not args.no_preempt:
        has_processing = any((root / ".processing").glob("*.json")) if (root / ".processing").exists() else False
        if tagged or has_processing:
            stopped = stop_worker()
            preempted, requeued = sweep_processing(root, tickers, forms, orig_priority)
            for x in preempted:
                tagged.append(x["new_id"])
                if x.get("ticker"):
                    tagged_tickers.add(x["ticker"].upper())

    if not tagged:
        print("ERROR: no matching untagged pending or in-flight tickets. Enqueue the job first, then engage.")
        return 1

    deadline = datetime.now(timezone.utc) + timedelta(hours=args.hours)
    state = {
        "engaged_at": datetime.now(timezone.utc).isoformat(),
        "deadline": deadline.isoformat(),
        "label": args.label,
        "hours": args.hours,
        "queue_root": str(root),
        "tagged_ids": tagged,
        "tagged_count": len(tagged),
        "tagged_tickers": sorted(tagged_tickers),
        "orig_priority": orig_priority,
    }
    if preempted:
        state["preempted"] = preempted
    if requeued:
        state["requeued"] = requeued
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    if MARKER.exists():
        MARKER.unlink()

    log(
        f"TURBO ENGAGED: tagged {len(tagged)} tickets with {HAIKU} at priority {PROMOTED_PRIORITY} "
        f"({len(preempted)} preempted from in-flight work, {len(requeued)} in-flight requeued unchanged), "
        f"cap {args.hours}h, label={args.label!r}"
    )
    print(f"Tagged {len(tagged)} tickets — that is the hard maximum Haiku can bill for.")
    print(f"Tagged tickets promoted to priority {PROMOTED_PRIORITY} — they drain before everything else.")
    for x in preempted:
        print(f"Preempted in-flight {x['ticker']}/{x['form']} — re-enqueued on Haiku as {x['new_id']}.")
    for x in requeued:
        print(f"Requeued in-flight {x['ticker']}/{x['form']} unchanged (worker bounce safety).")
    if stopped:
        wait_worker_back(stopped)
    elif args.no_preempt:
        log("no-preempt: worker not bounced — promotion applies at its next queue re-list")
        print("NOTE (--no-preempt): worker not bounced; tagged tickets jump the queue only after the current snapshot drains.")

    if args.no_watchdog:
        log("watchdog SKIPPED (--no-watchdog; test mode)")
        return 0
    wd = subprocess.Popen(
        ["nohup", PYTHON, str(Path(__file__).resolve()), "watchdog"],
        stdout=open("/dev/null", "w"), stderr=subprocess.STDOUT,
        preexec_fn=os.setpgrp,
    )
    state["watchdog_pid"] = wd.pid
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    log(f"watchdog started (pid {wd.pid}, interval {CHECK_INTERVAL_S:.0f}s, stall after {STALL_CHECKS} idle checks once claimed)")
    return 0


def do_revert(reason: str, *, kill_in_flight: bool = False) -> int:
    if not STATE.exists():
        print("Turbo not engaged; nothing to revert.")
        return 0
    state = read_json(STATE)
    root = Path(state.get("queue_root", DEFAULT_QUEUE_ROOT))
    n = untag_remaining(state, root)

    stopped_note = ""
    if kill_in_flight:
        # Stall semantics are claim-gated now, so a stall means Haiku claimed
        # work and stopped finishing it. Untagging pending tickets alone
        # leaves that burner running — stop the worker and requeue everything
        # in .processing, stripping the tag from tagged tickets.
        _, proc_ids, ok = remaining_tagged(state, root)
        if ok and proc_ids:
            stopped = stop_worker()
            orig = state.get("orig_priority", {})
            proc_dir = root / ".processing"
            killed = 0
            for p in sorted(proc_dir.glob("*.json")) if proc_dir.exists() else []:
                try:
                    d = json.loads(p.read_text())
                except json.JSONDecodeError:
                    continue

                def detox(nd, stem=p.stem):
                    if nd.get("model") == HAIKU:
                        nd["model"] = None
                    _restore_priority(nd, stem, orig)

                if _park_and_requeue(root, p, d, detox, "requeued_to"):
                    killed += 1
            stopped_note = f"; stopped worker and requeued {killed} in-flight ticket(s) untagged"
            if stopped:
                wait_worker_back(stopped)

    wd_pid = state.get("watchdog_pid")
    if wd_pid and wd_pid != os.getpid():
        try:
            os.kill(wd_pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    STATE.unlink()
    if MARKER.exists():
        MARKER.unlink()
    tail = "anything in-flight finishes its one filing" if not stopped_note else stopped_note.lstrip("; ")
    log(f"TURBO OFF ({reason}): untagged {n} still-pending tickets; {tail}")
    return 0


def cmd_revert(args) -> int:
    return do_revert(args.reason)


def cmd_status(args) -> int:
    if not STATE.exists():
        model = "?"
        try:
            model = read_json(CONFIG).get("indexing_model", "?")
        except FileNotFoundError:
            pass
        print(f"Turbo: OFF. default indexing_model = {model}")
        return 0
    state = read_json(STATE)
    root = Path(state.get("queue_root", DEFAULT_QUEUE_ROOT))
    pend, proc, ok = remaining_tagged(state, root)
    out = {
        "turbo": "ON",
        **{k: v for k, v in state.items() if k not in ("tagged_ids", "orig_priority")},
        "tagged_pending": len(pend) if ok else "monitor-failed",
        "tagged_in_flight": len(proc) if ok else "monitor-failed",
        "tagged_completed": state["tagged_count"] - len(pend) - len(proc) if ok else "monitor-failed",
    }
    print(json.dumps(out, indent=2))
    return 0


def cmd_watchdog(args) -> int:
    stall = 0
    monitor_fails = 0
    last_remaining = None
    claimed_ever = False
    while True:
        time.sleep(CHECK_INTERVAL_S)
        if not STATE.exists():
            log("watchdog: state file gone (manual revert); exiting")
            return 0
        state = read_json(STATE)
        root = Path(state.get("queue_root", DEFAULT_QUEUE_ROOT))
        if datetime.now(timezone.utc) >= datetime.fromisoformat(state["deadline"]):
            return do_revert("wall-clock cap reached")

        pend, proc, ok = remaining_tagged(state, root)
        if not ok:
            monitor_fails += 1
            if monitor_fails >= MONITOR_FAIL_LIMIT:
                return do_revert(f"{MONITOR_FAIL_LIMIT} consecutive monitoring failures (fail-safe)")
            continue
        monitor_fails = 0

        n = len(pend) + len(proc)
        if n == 0:
            return do_revert("all tagged tickets completed")

        # The stall clock only runs once a tagged ticket has been claimed.
        # Before that, "no progress" just means the queue hasn't reached the
        # tagged set — the 2026-09-15 DECK job was untagged 40 minutes in for
        # exactly that, then drained overnight on Ollama. Waiting is bounded
        # by the wall-clock cap, and costs nothing: Haiku bills nothing until
        # a tagged ticket is claimed.
        completed = state["tagged_count"] - n
        if not claimed_ever and (proc or completed > 0):
            claimed_ever = True
            log("watchdog: first tagged ticket claimed — stall clock armed")
        if not claimed_ever:
            log(f"watchdog: waiting — no tagged ticket claimed yet (tagged pending={n}); stall clock not started")
            last_remaining = n
            continue

        grew = new_files_since_marker(state.get("tagged_tickers"))
        progressed = grew or (last_remaining is not None and n < last_remaining)
        last_remaining = n
        if progressed:
            stall = 0
            log(f"watchdog: progress OK (tagged remaining={n}, in-flight={len(proc)})")
        else:
            stall += 1
            log(f"watchdog: NO progress (tagged remaining={n}, in-flight={len(proc)}, stall {stall}/{STALL_CHECKS})")
            if stall >= STALL_CHECKS:
                return do_revert(
                    "stalled — Haiku claimed work but is burning calls without completing filings",
                    kill_in_flight=True,
                )


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("engage")
    e.add_argument("--tickers", default="", help="comma-separated; default = all pending")
    e.add_argument("--forms", default="", help="comma-separated; default = all forms")
    e.add_argument("--hours", type=float, default=4.0)
    e.add_argument("--label", default="")
    e.add_argument("--root", default=str(DEFAULT_QUEUE_ROOT), help=argparse.SUPPRESS)
    e.add_argument("--no-watchdog", action="store_true", help=argparse.SUPPRESS)
    e.add_argument("--no-preempt", action="store_true",
                   help="do not stop/bounce the worker or preempt in-flight work (promotion waits for the next natural queue re-list)")
    e.set_defaults(fn=cmd_engage)
    r = sub.add_parser("revert")
    r.add_argument("--reason", default="manual")
    r.set_defaults(fn=cmd_revert)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    sub.add_parser("watchdog").set_defaults(fn=cmd_watchdog)
    args = p.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
