#!/usr/bin/env bash
# Respalda el pipeline en el repo. Ejecutar al terminar CADA video (y cada vez que se cambie un script):
#   bash pipeline/respaldo.sh <prefijo>      # ej.: bash pipeline/respaldo.sh ap
# Copia los scripts de trabajo de ~/work/<prefijo>/ (escenas, planos, JSON del Word) a pipeline/ejemplos/<tema>/
# y los scripts comunes de pipeline/src/ ya viven aquí. Luego hace commit y push.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:-}"
if [ -n "$P" ] && [ -d "$HOME/work/$P" ]; then
  mkdir -p "$R/pipeline/ejemplos/$P"; cp "$HOME/work/$P"/*.py "$HOME/work/$P"/*planos.json "$HOME/work/$P"/*docx.json "$R/pipeline/ejemplos/$P/" 2>/dev/null || true
fi
cd "$R"; git add pipeline; git commit -q -m "pipeline: respaldo de scripts${P:+ ($P)}

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01T7BqvCfKCTGPkuj515qXQt" || echo "sin cambios"; git push -q origin main && echo "respaldo OK"
