#!/usr/bin/env bash
# Genera la versión estática del portafolio en docs/ (la carpeta que publica GitHub Pages).
set -e
cd "$(dirname "$0")"
PY=".venv/Scripts/python"; [ -x "$PY" ] || PY=".venv/bin/python"
PYTHONUTF8=1 "$PY" -m reflex export --frontend-only --no-zip
rm -rf docs
cp -r .web/build/client docs
find docs -name "*.gz" -delete
touch docs/.nojekyll
echo "Listo: docs/ actualizado. Haz commit y push para publicar."
