#!/usr/bin/env sh
# Rebuild examples/ and work/, screenshot every slide at 390×844 and check the 1080×1920 PNG.
# Screenshots and a report per page land in work/shots/<page>/. Exits non-zero on any problem.
# Needs Python 3 and Node; Playwright installs on first run (dev-only, never used by the skill).
set -e
cd "$(dirname "$0")"
if command -v py >/dev/null 2>&1; then PY="py -3"; else PY=python3; fi
W=skills/ai-wrapped/scripts/wrapped.py
D=work/demo
mkdir -p "$D"

$PY examples/synthetic_export.py $D/claude-export.json
$PY examples/synthetic_export.py $D/sparse.json --sparse
$PY examples/synthetic_export.py $D/long.json --long

$PY $W $D/claude-export.json --year 2026 --tz +07:00 --name Sari --narrative examples/narrative.json --out examples/ai-wrapped.html
$PY $W $D/claude-export.json --year 2026 --tz +07:00 --lang en --anon --out examples/ai-wrapped.en.html
$PY $W $D/sparse.json --year 2026 --tz +07:00 --out $D/sparse.html
$PY $W $D/long.json --year 2026 --tz +07:00 --name "Maria Fransiska Anggraini Simanjuntak" --out $D/long.html
$PY $W $D/long.json --year 2026 --tz +07:00 --lang en --name "Bartholomew Wolfeschlegel" --out $D/long-en.html
pages="examples/ai-wrapped.html examples/ai-wrapped.en.html $D/sparse.html $D/long.html $D/long-en.html"

# The owner's real exports, if present. Output stays in work/ (gitignored); the CLI prints counts only.
if [ -d referensi/data ]; then
  mkdir -p work/real
  $PY $W referensi/data --year 2026 --tz +07:00 --out work/real/real.html
  pages="$pages work/real/real.html"
fi

[ -d node_modules/playwright ] || npm install --no-audit --no-fund
node dev/shoot.mjs work/shots $pages

# README demo image, from the synthetic example only
node dev/demo.mjs work/shots/ai-wrapped docs/demo.jpg
