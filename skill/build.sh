#!/bin/bash
# Fuente única de la skill de consulta: skill/fuente/SKILL.md.
# Genera la copia pública (skill/biblioteca-legislativa/), la de Claude
# (skill/dist/, .zip para subir en claude.ai → Ajustes → Skills) e instala la de Codex.
# Uso: skill/build.sh [publica] [claude] [codex]   (sin argumentos: las tres)
set -euo pipefail
cd "$(dirname "$0")/.."
exec /usr/bin/python3 skill/build.py "$@"
