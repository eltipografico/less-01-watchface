#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo 'Instala Python 3.' >&2; exit 1; }
command -v node >/dev/null || { echo 'Instala Node.js 24 LTS (nodejs.org).' >&2; exit 1; }
command -v npm >/dev/null || { echo 'Instala npm junto con Node.js.' >&2; exit 1; }
node -e 'if (+process.versions.node.split(".")[0] < 24) { console.error("Se requiere Node 24 o superior"); process.exit(1) }'
python3 -m venv .venv
.venv/bin/python -m pip install 'Pillow==11.3.0'
(cd vendor/band10-toolkit && npm ci --no-audit --no-fund --ignore-scripts)
echo 'Todo listo. Ejecuta bash build.sh'
