#!/bin/bash
# Self-test for sec-queue-watch.py's staleness logic.
#
# A checker nobody tests is a checker that silently rots — the same reason
# Skills/clarion-thesis-write/tests/selftest.sh exists.
#
# What this guards: "is a filing's extraction current?" is decided by ANCESTRY
# against the last commit that touched indexing code, not by string-comparing
# the filing's stamp to HEAD.
#
# The string comparison was wrong in both directions. Every unrelated commit —
# a docs edit, a skill tweak, a merge — moved HEAD and flagged all ~10,600
# filings for reindex, and that wall of noise is exactly what would hide a
# genuinely stale ticker. It also punished merges: the 20-F fix (2026-08-22)
# had to be landed as a fast-forward purely so HEAD would keep matching the
# hash an 8-hour rebuild was stamping its output with.
#
# Run after ANY edit to the staleness or code-commit functions in
# sec-queue-watch.py. Exit 0 = the logic still holds.

set -u
SCRIPT="$(dirname "$0")/../scripts/sec-queue-watch.py"
PY=/usr/local/bin/python

if [ ! -f "$SCRIPT" ]; then
    echo "FAIL: $SCRIPT not found"
    exit 1
fi

"$PY" - "$SCRIPT" <<'PYEOF'
import importlib.util
import subprocess
import sys

spec = importlib.util.spec_from_file_location("w", sys.argv[1])
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)

REPO = w.REPO


def have(commit: str) -> bool:
    r = subprocess.run(
        ["git", "-C", REPO, "cat-file", "-e", f"{commit}^{{commit}}"],
        capture_output=True,
    )
    return r.returncode == 0


# Resolved from live history rather than hard-coded, so the test keeps working
# as the repo moves. `code` is the newest commit touching indexing code; `head`
# is the repo tip, which may have advanced past it for unrelated reasons.
code = w.indexing_code_commit()
head = w.current_commit()
if not code or not head:
    print("FAIL: could not resolve indexing-code commit or HEAD from git")
    sys.exit(1)

parent = subprocess.run(
    ["git", "-C", REPO, "rev-parse", "--short", f"{code}^"],
    capture_output=True, text=True,
).stdout.strip()

failures = 0


def check(label: str, got, want) -> None:
    global failures
    ok = got == want
    if not ok:
        failures += 1
    print(f"  [{'ok ' if ok else 'FAIL'}] {label}: got {got}, want {want}")


print(f"indexing-code commit = {code} · HEAD = {head}")

# A filing built at the code commit itself is current.
check("built at the code commit is fresh",
      w.built_with_current_code(code, code), True)

# A filing built at the commit immediately BEFORE the extractor changed is not.
if parent and have(parent):
    check("built one commit before the extractor change is stale",
          w.built_with_current_code(parent, code), False)
else:
    print("  [skip] no resolvable parent commit")

# THE REGRESSION THIS FILE EXISTS FOR: when HEAD has advanced past the code
# commit for unrelated reasons, filings built at HEAD are still fresh. The old
# string comparison called these stale.
if head != code:
    check("built at a HEAD that advanced for unrelated reasons is fresh",
          w.built_with_current_code(head, code), True)
else:
    # HEAD == code today, so synthesise the case from history instead: find the
    # newest commit that does NOT touch indexing code and check a filing stamped
    # with it reads fresh against the code commit that preceded it.
    log = subprocess.run(
        ["git", "-C", REPO, "log", "--format=%h", "-40"],
        capture_output=True, text=True,
    ).stdout.split()
    synthesised = False
    for c in log:
        c_code = subprocess.run(
            ["git", "-C", REPO, "log", "-1", "--format=%h", c, "--",
             *w.INDEXING_CODE_PATHS],
            capture_output=True, text=True,
        ).stdout.strip()
        if c_code and c_code != c:
            check(f"unrelated commit {c} reads fresh against its code commit {c_code}",
                  w.built_with_current_code(c, c_code), True)
            synthesised = True
            break
    if not synthesised:
        print("  [skip] no unrelated commit found in the last 40 to synthesise from")

# A commit git cannot place on the graph is reported stale — the safe
# direction: ask for a probably-unnecessary reindex rather than vouch for
# extraction that cannot be verified.
check("unknown commit is stale",
      w.built_with_current_code("deadbee", code), False)

# An unrelated path must never move the reference point.
unrelated = subprocess.run(
    ["git", "-C", REPO, "log", "-1", "--format=%h", "--", "README.md"],
    capture_output=True, text=True,
).stdout.strip()
if unrelated and unrelated != code:
    print(f"  [ok ] README-only history ({unrelated}) is not the code commit ({code})")

print()
if failures:
    print(f"FAIL — {failures} assertion(s) failed")
    sys.exit(1)
print("PASS — staleness logic intact")
PYEOF
