#!/usr/bin/env bash
# snapshot-letter.sh — freeze a point-in-time copy of the current investor letter
# before making material edits. The archive becomes the "point-in-time memory"
# the Clarion System learns from.
#
# Usage:
#   snapshot-letter.sh                # snapshot current year letter with today's date
#   snapshot-letter.sh 2026           # explicit year
#   snapshot-letter.sh 2026 2026-06-30 # explicit year + snapshot date
#
# Behavior:
#   - Reads the source-of-truth letter at clarion/letters/{YEAR}-letter.md
#   - Writes a frozen copy to clarion/letters/archive/{YEAR}-letter-{DATE}.md
#   - Refuses to overwrite an existing snapshot for the same date
#   - Prints the resulting path

set -euo pipefail

LETTERS_DIR="${CLARION_LETTERS_ROOT:-/home/workspace/clarion/letters}"
ARCHIVE_DIR="${LETTERS_DIR}/archive"
YEAR="${1:-$(date -u +%Y)}"
DATE="${2:-$(date -u +%Y-%m-%d)}"

SRC="${LETTERS_DIR}/${YEAR}-letter.md"
DST="${ARCHIVE_DIR}/${YEAR}-letter-${DATE}.md"

if [[ ! -f "$SRC" ]]; then
  echo "ERROR: source letter not found: $SRC" >&2
  exit 1
fi

mkdir -p "$ARCHIVE_DIR"

if [[ -f "$DST" ]]; then
  echo "ERROR: snapshot already exists for ${DATE}: $DST" >&2
  echo "       refusing to overwrite — pick a different date, or rm the existing file first" >&2
  exit 1
fi

cp "$SRC" "$DST"
echo "snapshot written: $DST"
echo "size: $(wc -c < "$DST") bytes"
