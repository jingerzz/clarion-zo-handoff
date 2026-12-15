import subprocess
import time
import os
import sys
import json

TICKER = sys.argv[1] if len(sys.argv) > 1 else "ASTS"
EXPECTED = int(sys.argv[2]) if len(sys.argv) > 2 else 41
CHECK_INTERVAL = 180  # 3 minutes
MAX_WAIT = 14400  # 4 hours max

start = time.time()
script = "/home/workspace/clarion-intelligence-system/skills/clarion-sec-research/scripts/research.py"

def check_status():
    result = subprocess.run(
        ["python", script, "status", TICKER],
        capture_output=True, text=True, timeout=30
    )
    output = result.stdout
    # Count indexed filings
    indexed = output.count("| 10-K") + output.count("| 10-Q") + output.count("| 8-K") + \
              output.count("| 4 ") + output.count("| 3 ") + output.count("| 144") + \
              output.count("| S-8") + output.count("| ARS") + output.count("| DEFA") + \
              output.count("| DEF ") + output.count("| SCHEDULE")
    # Better approach: count lines with filing table format
    lines = output.split('\n')
    count = sum(1 for l in lines if l.startswith('| ') and 'filed' not in l.lower() and 'Form' not in l and '---' not in l and l.strip('| ').strip())
    # Simpler: count the filing rows by looking at the table
    in_table = False
    filing_count = 0
    for line in lines:
        if '| Form | Filed |' in line:
            in_table = True
            continue
        if in_table and line.startswith('|') and '---' not in line:
            filing_count += 1
    return filing_count, output

print(f"Monitoring {TICKER} SEC indexing... expected {EXPECTED} filings", flush=True)
print(f"Checks every {CHECK_INTERVAL}s, max wait {MAX_WAIT}s", flush=True)

last_count = 0
while time.time() - start < MAX_WAIT:
    count, output = check_status()
    if count != last_count:
        print(f"[{time.strftime('%H:%M:%S')}] Indexed: {count}/{EXPECTED}", flush=True)
        last_count = count
    if count >= EXPECTED:
        elapsed = int((time.time() - start) / 60)
        print(f"DONE: All {count} filings indexed in ~{elapsed} min", flush=True)
        # Signal completion with a file marker
        with open(f"/home/workspace/clarion/sec/.indexed-{TICKER}", "w") as f:
            f.write(f"complete {time.strftime('%Y-%m-%d %H:%M:%S UTC')}")
        sys.exit(0)
    time.sleep(CHECK_INTERVAL)

print(f"TIMEOUT after {MAX_WAIT}s — {last_count}/{EXPECTED} indexed", flush=True)
sys.exit(1)
