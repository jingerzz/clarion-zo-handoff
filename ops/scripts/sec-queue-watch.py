#!/usr/bin/env python
"""Monitor the Clarion SEC indexer: liveness, progress, and extraction quality.

`research.py doctor` answers "is the indexer running the current code?".
It does not answer the three questions that actually cost us filings:

  1. Is the queue *moving*, or is an item wedged in `.processing`?
  2. Did filings that reported success actually extract anything?
  3. Does what we indexed match what EDGAR has?

Failure (2) is the expensive one. Every 10-Q in the corpus indexed as a
~250-byte risk-factors stub for months and reported `indexed` the whole
time, because a successful extraction of nothing is indistinguishable
from a successful extraction at the status layer.

Exit codes: 0 clean, 1 warnings, 2 problems needing intervention.
"""

from __future__ import annotations

import argparse
import functools
import gzip
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_ROOT = Path(os.environ.get("CLARION_DATA_ROOT", "/home/workspace/clarion"))
QUEUE = DATA_ROOT / "queue"
SEC = DATA_ROOT / "sec"
INDEXER_LOG = Path("/dev/shm/sec-indexer_err.log")
TIMING_HISTORY = DATA_ROOT / "sec" / ".cache" / "indexer-timings.json"
OLLAMA_LOG = Path("/dev/shm/ollama.log")
OLLAMA_PS = "http://127.0.0.1:11434/api/ps"

# A filing whose extracted tree is smaller than this is boilerplate, not content.
# The 10-Q stubs were ~1.9KB serialized; a real quarterly runs 100KB-1MB.
DEGENERATE_TREE_BYTES = 20_000
# Forms where curated section extraction should yield real narrative.
NARRATIVE_FORMS = {"10-K", "10-Q", "20-F"}
# How long an item may sit in .processing before we call it wedged, when
# there is no sign of LLM activity behind it.
STALL_MINUTES = 20
# Age alone never proves a wedge. A 20-F is hundreds of pages and chunks into
# ~60-80 sequential LLM calls at ~65s each, so an hour-plus in flight is normal
# work, and declaring it stalled would have the automation orphan the item and
# restart — destroying real progress. Only an *idle* LLM proves nothing is
# happening. This ceiling is the backstop for the case where ollama looks busy
# serving something else entirely.
HARD_STALL_MINUTES = 240
# No LLM call completed in this long => the indexer is not doing LLM work.
LLM_IDLE_SECONDS = 300


def now() -> datetime:
    return datetime.now(timezone.utc)


def parse_ts(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def age_minutes(ts: datetime | None) -> float | None:
    if ts is None:
        return None
    return (now() - ts).total_seconds() / 60.0


def load_json(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text())
    except Exception:
        return None


# ---------------------------------------------------------------- queue state


def queue_state() -> dict:
    pending = sorted(QUEUE.glob("*.json"))
    processing = sorted((QUEUE / ".processing").glob("*.json"))
    failed = sorted((QUEUE / ".failed").glob("*.json"))
    orphaned = sorted((QUEUE / ".orphaned").glob("*.json"))
    done = list((QUEUE / ".done").glob("*.json"))

    def summarize(paths: list[Path]) -> list[dict]:
        out = []
        for p in paths:
            d = load_json(p) or {}
            out.append(
                {
                    "id": d.get("id", p.stem),
                    "ticker": d.get("ticker"),
                    "form": d.get("form"),
                    "accession": d.get("accession"),
                    "requested_at": d.get("requested_at"),
                    "error": d.get("error"),
                    "mtime": datetime.fromtimestamp(p.stat().st_mtime, timezone.utc),
                }
            )
        return out

    cutoff = now() - timedelta(hours=24)
    done_24h = sum(
        1
        for p in done
        if datetime.fromtimestamp(p.stat().st_mtime, timezone.utc) >= cutoff
    )

    return {
        "pending": summarize(pending),
        "processing": summarize(processing),
        "failed": summarize(failed),
        "orphaned": summarize(orphaned),
        "done_total": len(done),
        "done_24h": done_24h,
    }


# ------------------------------------------------------------------- liveness


def indexer_process() -> dict:
    """Is the sec-indexer process alive, and on which commit did it start?"""
    try:
        out = subprocess.run(
            ["pgrep", "-af", "sec-indexer"],
            capture_output=True,
            text=True,
            timeout=10,
        ).stdout
    except Exception:
        out = ""
    alive = any("sec-indexer" in line for line in out.splitlines())

    commit, started = None, None
    if INDEXER_LOG.exists():
        # Last "starting (version=0.1.0+gXXXXXXX)" line wins.
        for line in reversed(INDEXER_LOG.read_text(errors="replace").splitlines()):
            m = re.search(r"^([\d\-]+ [\d:,]+) INFO sec-indexer starting .*\+g([0-9a-f]+)", line)
            if m:
                started = m.group(1)
                commit = m.group(2)
                break
    return {"alive": alive, "commit": commit, "started": started}


def llm_activity() -> dict:
    """Seconds since ollama last completed a chat call, and whether a model is loaded.

    The indexer is serial and mostly LLM-bound, so ollama's access log is the
    truest signal of progress: a wedged indexer leaves it silent.
    """
    last_call, secs_since = None, None
    if OLLAMA_LOG.exists():
        try:
            tail = subprocess.run(
                ["tail", "-n", "400", str(OLLAMA_LOG)],
                capture_output=True,
                text=True,
                timeout=10,
            ).stdout
        except Exception:
            tail = ""
        for line in reversed(tail.splitlines()):
            m = re.search(r"(\d{4}/\d{2}/\d{2}) - (\d{2}:\d{2}:\d{2}).*POST\s+\"/api/chat\"", line)
            if m:
                stamp = datetime.strptime(
                    f"{m.group(1)} {m.group(2)}", "%Y/%m/%d %H:%M:%S"
                ).replace(tzinfo=timezone.utc)
                last_call = stamp.isoformat()
                secs_since = (now() - stamp).total_seconds()
                break

    loaded = []
    try:
        with urllib.request.urlopen(OLLAMA_PS, timeout=5) as r:
            loaded = [m.get("name") for m in json.load(r).get("models", [])]
    except Exception:
        pass

    return {"last_chat": last_call, "seconds_since_chat": secs_since, "loaded": loaded}


def processing_started() -> dict[str, datetime]:
    """When each in-flight item actually began, keyed by queue id.

    The `.processing/*.json` mtime is the *enqueue* time carried over by the
    move, and `requested_at` is older still — both overstate in-flight age,
    which would fire false stalls. The indexer's own "processing <id>" line is
    the only record of when work really started, and it is re-emitted after a
    restart requeues an item.
    """
    started: dict[str, datetime] = {}
    if not INDEXER_LOG.exists():
        return started
    try:
        tail = subprocess.run(
            ["tail", "-n", "2000", str(INDEXER_LOG)],
            capture_output=True,
            text=True,
            timeout=10,
        ).stdout
    except Exception:
        return started
    for line in tail.splitlines():
        m = re.search(r"^([\d\-]+ [\d:]+),\d+ INFO processing (\w+) \(", line)
        if m:
            try:
                started[m.group(2)] = datetime.strptime(
                    m.group(1), "%Y-%m-%d %H:%M:%S"
                ).replace(tzinfo=timezone.utc)
            except ValueError:
                continue
    return started


def harvest_timings() -> list[dict]:
    """Merge new timing lines into a durable history and return the whole set.

    The indexer log lives in /dev/shm, so it is wiped on every reboot and
    truncated on restart — right now it holds four lines. Without a durable
    copy the ETA is computed from whatever survived the last restart, which is
    how it came to claim "44 min" for a queue of 104 filings by extrapolating
    from three empty 10-Q stubs. Keyed by accession so re-runs are idempotent.
    """
    history: dict[str, dict] = {}
    if TIMING_HISTORY.exists():
        for row in load_json(TIMING_HISTORY) or []:
            history[f"{row.get('accession')}:{row.get('seconds')}"] = row

    if INDEXER_LOG.exists():
        try:
            text = INDEXER_LOG.read_text(errors="replace")
        except Exception:
            text = ""
        for line in text.splitlines():
            m = re.search(r"timing (\S+) (\S+) form=(\S+) total=([\d.]+)s", line)
            if m:
                row = {
                    "ticker": m.group(1),
                    "accession": m.group(2),
                    "form": m.group(3),
                    "seconds": float(m.group(4)),
                }
                history[f"{row['accession']}:{row['seconds']}"] = row

    rows = list(history.values())
    try:
        TIMING_HISTORY.parent.mkdir(parents=True, exist_ok=True)
        TIMING_HISTORY.write_text(json.dumps(rows, indent=1))
    except Exception:
        pass
    return rows


def eta_minutes(pending: list[dict], timings: list[dict]) -> tuple[float | None, str]:
    """Form-aware ETA. A 10-K runs ~12 min; an empty 10-Q ran 18s. Mixing them
    produces a number that is confidently wrong, so bucket by form and say how
    thin the evidence is."""
    if not timings or not pending:
        return None, ""

    by_form: dict[str, list[float]] = {}
    for t in timings:
        by_form.setdefault(t["form"], []).append(t["seconds"])
    all_secs = sorted(t["seconds"] for t in timings)
    overall_median = all_secs[len(all_secs) // 2]

    total = 0.0
    thin: set[str] = set()
    for item in pending:
        form = item.get("form") or "?"
        samples = sorted(by_form.get(form, []))
        if len(samples) >= 3:
            total += samples[len(samples) // 2]
        else:
            thin.add(form)
            total += overall_median

    note = ""
    if thin:
        note = (f" — low confidence: no timing history for {', '.join(sorted(thin)[:5])}"
                f", fell back to the corpus median")
    return total / 60.0, note


# --------------------------------------------------------- extraction quality


def audit_corpus(tickers: list[str] | None) -> list[dict]:
    """Flag filings that indexed 'successfully' but hold no real content."""
    findings = []
    roots = (
        [SEC / t for t in tickers]
        if tickers
        else [p for p in SEC.iterdir() if p.is_dir() and not p.name.startswith(".")]
    )
    for root in roots:
        if not root.is_dir():
            continue
        ticker = root.name
        for meta_path in sorted(root.glob("*.meta.json")):
            meta = load_json(meta_path) or {}
            acc = meta_path.name.replace(".meta.json", "")
            form = (meta.get("metadata") or {}).get("form") or "?"
            labels = meta.get("section_labels") or []
            commit = meta.get("indexer_commit")

            tree_path = root / f"{acc}.tree.json.gz"
            tree_bytes = None
            if tree_path.exists():
                try:
                    tree_bytes = len(gzip.open(tree_path).read())
                except Exception:
                    tree_bytes = None

            issues = []
            if form in NARRATIVE_FORMS:
                if tree_bytes is not None and tree_bytes < DEGENERATE_TREE_BYTES:
                    issues.append(f"tree only {tree_bytes:,}B")
                if "mdna" not in labels:
                    issues.append("no MD&A section")
                if form in {"10-K", "20-F"} and "financial_statements" not in labels:
                    issues.append("no financial statements")
            if issues:
                findings.append(
                    {
                        "ticker": ticker,
                        "form": form,
                        "accession": acc,
                        "labels": labels,
                        "tree_bytes": tree_bytes,
                        "indexer_commit": commit,
                        "issues": issues,
                    }
                )
    return findings


REPO = "/home/workspace/clarion-intelligence-system"

# Paths whose contents decide what an indexing run writes to disk. A commit that
# touches none of these cannot change extraction output, so it must not mark the
# corpus stale.
#
# Staleness used to be `filing.indexer_commit != git rev-parse HEAD`. That is
# wrong in both directions: every unrelated commit — a docs edit, a skill tweak —
# flagged all ~10,600 filings for reindex, and the resulting wall of noise is
# exactly what would hide a genuinely stale ticker. It also punished merges. The
# 20-F fix (2026-08-22) had to be landed as a fast-forward purely so that HEAD
# would keep matching the hash an 8-hour rebuild was stamping its output with;
# a normal merge commit would have reported the whole finished run as stale.
INDEXING_CODE_PATHS = (
    "lib/ai_buffett_zo/secrag",
    "lib/ai_buffett_zo/indexer",
)


def _git(*args: str, timeout: int = 10) -> subprocess.CompletedProcess[str] | None:
    try:
        return subprocess.run(
            ["git", "-C", REPO, *args], capture_output=True, text=True, timeout=timeout
        )
    except Exception:
        return None


def current_commit() -> str | None:
    r = _git("rev-parse", "--short", "HEAD")
    return (r.stdout.strip() or None) if r else None


def indexing_code_commit() -> str | None:
    """Short hash of the newest commit touching code that affects indexer output.

    This — not HEAD — is what a filing's extraction has to keep up with.
    """
    r = _git("log", "-1", "--format=%h", "--", *INDEXING_CODE_PATHS)
    return (r.stdout.strip() or None) if r else None


@functools.lru_cache(maxsize=None)
def built_with_current_code(filing_commit: str, code_commit: str) -> bool:
    """Did a filing built at ``filing_commit`` already contain the current extractor?

    True when ``code_commit`` is an ancestor of (or identical to) the commit the
    filing was indexed at. Ancestry rather than equality is the point: after an
    unrelated commit moves HEAD, filings built at the older hash still contain
    the current extraction code and are not stale.

    A ``filing_commit`` git no longer knows — an abandoned branch, a rewritten
    history — cannot be placed on the graph, so it is reported stale. That is the
    safe direction: it asks for a reindex that is probably unnecessary rather
    than vouching for extraction it cannot verify.
    """
    if filing_commit == code_commit:
        return True
    probe = _git("cat-file", "-e", f"{filing_commit}^{{commit}}")
    if probe is None or probe.returncode != 0:
        return False
    r = _git("merge-base", "--is-ancestor", code_commit, filing_commit)
    return r is not None and r.returncode == 0


def stale_extractions(tickers: list[str] | None, code_commit: str | None) -> list[dict]:
    """Filings extracted before the current indexing code — `reindex` picks these up."""
    if not code_commit:
        return []
    out = []
    roots = (
        [SEC / t for t in tickers]
        if tickers
        else [p for p in SEC.iterdir() if p.is_dir() and not p.name.startswith(".")]
    )
    for root in roots:
        if not root.is_dir():
            continue
        for meta_path in sorted(root.glob("*.meta.json")):
            meta = load_json(meta_path) or {}
            commit = meta.get("indexer_commit")
            form = (meta.get("metadata") or {}).get("form") or "?"
            if commit and not built_with_current_code(commit, code_commit):
                out.append(
                    {
                        "ticker": root.name,
                        "form": form,
                        "accession": meta_path.name.replace(".meta.json", ""),
                        "indexer_commit": commit,
                    }
                )
    return out


# ---------------------------------------------------------------- coverage


def edgar_filings(ticker: str, forms: set[str], count: int = 4) -> list[dict]:
    """What EDGAR actually has, so we can see what we never asked for."""
    tickers_map = DATA_ROOT / "sec" / ".cache" / "company_tickers.json"
    overrides = DATA_ROOT / "sec" / ".cache" / "ticker_overrides.json"
    cik = None
    for path in (overrides, tickers_map):
        data = load_json(path) if path.exists() else None
        if not data:
            continue
        entries = data.values() if isinstance(data, dict) else data
        for e in entries:
            if isinstance(e, dict) and str(e.get("ticker", "")).upper() == ticker.upper():
                cik = int(e["cik_str"] if "cik_str" in e else e.get("cik"))
                break
        if cik:
            break
    if cik is None:
        return []

    url = f"https://data.sec.gov/submissions/CIK{cik:010d}.json"
    req = urllib.request.Request(
        url, headers={"User-Agent": os.environ.get("SEC_USER_AGENT", "Clarion research@clarion.example")}
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
    except Exception:
        return []

    recent = data.get("filings", {}).get("recent", {})
    rows = []
    seen: dict[str, int] = {}
    for form, acc, date in zip(
        recent.get("form", []), recent.get("accessionNumber", []), recent.get("filingDate", [])
    ):
        if form not in forms:
            continue
        if seen.get(form, 0) >= count:
            continue
        seen[form] = seen.get(form, 0) + 1
        rows.append({"form": form, "accession": acc, "filed": date})
    return rows


def coverage(tickers: list[str]) -> list[dict]:
    forms = {"10-K", "10-Q", "20-F"}
    out = []
    for t in tickers:
        want = edgar_filings(t, forms)
        have = {p.name.replace(".meta.json", "") for p in (SEC / t).glob("*.meta.json")} if (SEC / t).is_dir() else set()
        missing = [w for w in want if w["accession"] not in have]
        out.append({"ticker": t, "expected": len(want), "indexed": len(want) - len(missing), "missing": missing})
        time.sleep(0.2)  # SEC fair-use
    return out


# ------------------------------------------------------------------- report


def build_report(tickers: list[str] | None, do_coverage: bool) -> tuple[list[str], int]:
    lines: list[str] = []
    severity = 0

    q = queue_state()
    proc = indexer_process()
    llm = llm_activity()
    head = current_commit()
    code_commit = indexing_code_commit()

    lines.append("## SEC indexer watch")
    lines.append("")
    lines.append(f"**Queue** — pending {len(q['pending'])} · in flight {len(q['processing'])} · "
                 f"done 24h {q['done_24h']} · done total {q['done_total']} · "
                 f"failed {len(q['failed'])} · orphaned {len(q['orphaned'])}")

    # --- liveness
    if not proc["alive"]:
        severity = max(severity, 2)
        lines.append("- **PROBLEM: sec-indexer process is not running.** Restart the service.")
    else:
        lines.append(f"- Process alive (commit `{proc['commit']}`, started {proc['started']}).")

    # Only actionable when the running process predates the current *indexing*
    # code. A HEAD that has moved for unrelated reasons is not a reason to
    # restart a service that is mid-rebuild.
    if code_commit and proc["commit"] and not built_with_current_code(proc["commit"], code_commit):
        severity = max(severity, 1)
        lines.append(f"- **WARN: indexer is on `{proc['commit']}`, which predates the current "
                     f"indexing code `{code_commit}`.** Restart the service, then `research.py reindex`.")

    secs = llm["seconds_since_chat"]
    if llm["loaded"]:
        lines.append(f"- Ollama: {', '.join(llm['loaded'])} loaded"
                     + (f", last chat {secs:.0f}s ago." if secs is not None else "."))
    else:
        lines.append("- Ollama: no model resident.")

    # --- stall detection
    started_at = processing_started()
    for item in q["processing"]:
        age = age_minutes(started_at.get(item["id"]))
        if age is None:  # no log record — fall back to the enqueue stamp
            age = age_minutes(parse_ts(item["requested_at"])) or age_minutes(item["mtime"])
        label = f"{item['ticker']}/{item['form']}@{item['accession']}"
        llm_idle = secs is None or secs > LLM_IDLE_SECONDS
        if age is None:
            continue
        if age > STALL_MINUTES and llm_idle:
            severity = max(severity, 2)
            idle = "no ollama log" if secs is None else f"last LLM call {secs / 60:.0f} min ago"
            lines.append(f"- **PROBLEM: `{label}` in flight {age:.0f} min, {idle}.** Wedged — "
                         "move it to `.orphaned` and restart.")
        elif age > HARD_STALL_MINUTES:
            severity = max(severity, 2)
            lines.append(f"- **PROBLEM: `{label}` in flight {age:.0f} min** (ceiling {HARD_STALL_MINUTES}). "
                         "LLM is busy but not obviously on this item — investigate before restarting.")
        elif age > STALL_MINUTES:
            lines.append(f"- `{label}` in flight {age:.0f} min — long, but LLM active {secs:.0f}s ago "
                         "(large filings chunk into many sequential calls).")
        else:
            lines.append(f"- In flight: `{label}` ({age:.0f} min).")

    if q["pending"] and not q["processing"] and proc["alive"]:
        severity = max(severity, 2)
        lines.append(f"- **PROBLEM: {len(q['pending'])} pending but nothing in flight.** Indexer is idle with work queued.")

    if q["orphaned"]:
        lines.append(f"- {len(q['orphaned'])} orphaned item(s) parked from prior crashes (informational).")

    # --- ETA
    timings = harvest_timings()
    if timings and q["pending"]:
        eta, note = eta_minutes(q["pending"], timings)
        if eta is not None:
            hrs = f"~{eta / 60:.1f}h" if eta >= 90 else f"~{eta:.0f} min"
            lines.append(f"- ETA: {hrs} for {len(q['pending'])} pending "
                         f"(from {len(timings)} recorded filings){note}.")

    # --- failures
    if q["failed"]:
        by_err: dict[str, int] = {}
        for f in q["failed"]:
            key = (f.get("error") or "unknown")[:90]
            by_err[key] = by_err.get(key, 0) + 1
        lines.append("")
        lines.append(f"**Failed ({len(q['failed'])})**")
        for err, n in sorted(by_err.items(), key=lambda kv: -kv[1])[:5]:
            lines.append(f"- {n}× `{err}`")

    # --- extraction quality (the check that would have caught the 10-Q bug)
    findings = audit_corpus(tickers)
    lines.append("")
    if findings:
        severity = max(severity, 1)
        lines.append(f"**Extraction quality — {len(findings)} filing(s) indexed with no usable content**")
        for f in findings[:25]:
            lines.append(f"- {f['ticker']} {f['form']} `{f['accession']}` — {'; '.join(f['issues'])} "
                         f"(built by `{f['indexer_commit']}`)")
        if len(findings) > 25:
            lines.append(f"- …and {len(findings) - 25} more")
    else:
        lines.append("**Extraction quality** — all narrative filings hold real content.")

    stale = stale_extractions(tickers, code_commit)
    if stale:
        severity = max(severity, 1)
        by_ticker: dict[str, int] = {}
        for s in stale:
            by_ticker[s["ticker"]] = by_ticker.get(s["ticker"], 0) + 1
        lines.append("")
        lines.append(f"**Stale extraction — {len(stale)} filing(s) built before the current "
                     f"indexing code `{code_commit}`**")
        lines.append("- " + ", ".join(f"{k} ({v})" for k, v in sorted(by_ticker.items())))
        lines.append("- Fix: `research.py reindex <TICKER>` re-extracts these under current code.")

    # --- coverage
    if do_coverage and tickers:
        lines.append("")
        lines.append("**Coverage vs EDGAR** (10-K / 10-Q / 20-F, latest 4 each)")
        for c in coverage(tickers):
            if c["expected"] == 0:
                lines.append(f"- {c['ticker']}: could not resolve CIK — ticker map gap.")
                severity = max(severity, 1)
            elif c["missing"]:
                severity = max(severity, 1)
                miss = ", ".join(f"{m['form']} {m['filed']}" for m in c["missing"][:6])
                lines.append(f"- {c['ticker']}: {c['indexed']}/{c['expected']} — missing {miss}")
            else:
                lines.append(f"- {c['ticker']}: {c['indexed']}/{c['expected']} complete.")

    lines.append("")
    lines.append(f"*Clarion · {now().strftime('%Y-%m-%d %H:%M')} UTC · exit {severity}*")
    return lines, severity


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tickers", nargs="*", help="Limit quality/coverage checks to these tickers.")
    ap.add_argument("--coverage", action="store_true", help="Also check indexed set against EDGAR (network).")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable state instead of markdown.")
    ap.add_argument("--watch", action="store_true", help="Block until the queue drains or stalls.")
    ap.add_argument("--interval", type=int, default=120, help="Seconds between --watch polls (default 120).")
    ap.add_argument("--timeout", type=int, default=21600, help="Max seconds to --watch (default 6h).")
    ap.add_argument("--quiet-if-clean", action="store_true", help="Print nothing when exit would be 0.")
    args = ap.parse_args()

    tickers = [t.upper() for t in args.tickers] or None

    if args.json:
        payload = {
            "queue": queue_state(),
            "process": indexer_process(),
            "llm": llm_activity(),
            "head": current_commit(),
            "indexing_code_commit": indexing_code_commit(),
            "quality": audit_corpus(tickers),
        }
        print(json.dumps(payload, indent=2, default=str))
        return 0

    if args.watch:
        deadline = time.time() + args.timeout
        while time.time() < deadline:
            q = queue_state()
            if not q["pending"] and not q["processing"]:
                break
            lines, sev = build_report(tickers, do_coverage=False)
            if sev >= 2:
                print("\n".join(lines))
                print("\n**Stopped watching — indexer needs intervention.**")
                return 2
            print(f"[{now().strftime('%H:%M:%S')}] pending {len(q['pending'])}, "
                  f"in flight {len(q['processing'])}", flush=True)
            time.sleep(args.interval)

    lines, severity = build_report(tickers, do_coverage=args.coverage)
    if not (args.quiet_if_clean and severity == 0):
        print("\n".join(lines))
    return severity


if __name__ == "__main__":
    sys.exit(main())
