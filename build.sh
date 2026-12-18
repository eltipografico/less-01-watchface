#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="${ETG_PYTHON:-.venv/bin/python}"
TK=vendor/band10-toolkit
[ -x "$PY" ] && [ -d "$TK/node_modules" ] || { echo 'Primero ejecuta bash setup.sh' >&2; exit 1; }
if [ "${1:-}" = '--art' ]; then
  echo "The final artwork is in assets/ and script/. Edit those files directly; the legacy generator does not reproduce this release." >&2
  exit 1
fi
"$PY" render_preview.py
node --experimental-transform-types tools/face-calib/pack.mts .
OUT=$("$PY" -c 'import json; print(json.load(open("manifest.json"))["output"])')
node --experimental-transform-types "$TK/cli/index.ts" inspect "dist/$OUT.bin" --json > inspection.json
"$PY" -c 'import json,sys;r=json.load(open("inspection.json")); print("Avisos:",r["warnings"]); sys.exit(bool(r["warnings"]))'
cp "dist/$OUT.bin" "dist/$OUT.face"
echo "BIN compilado: dist/$OUT.bin"
