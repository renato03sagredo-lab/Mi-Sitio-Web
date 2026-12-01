#!/usr/bin/env bash
# Genera la versión estática del portafolio en docs/ (la carpeta que publica GitHub Pages).
set -e
cd "$(dirname "$0")"
PY=".venv/Scripts/python"; [ -x "$PY" ] || PY=".venv/bin/python"
PYTHONUTF8=1 "$PY" -m reflex export --frontend-only --no-zip
rm -rf docs
# Con frontend_path, Reflex exporta dentro de una subcarpeta: se copia su contenido.
SRC=.web/build/client
SUB=$(ls -d "$SRC"/*/ 2>/dev/null | while read d; do [ -f "$d/index.html" ] && echo "$d"; done | head -1)
cp -r "${SUB:-$SRC}" docs
find docs -name "*.gz" -delete
touch docs/.nojekyll
echo "Listo: docs/ actualizado. Haz commit y push para publicar."
