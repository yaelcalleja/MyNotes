#!/usr/bin/env bash
# Deja el sistema en el estado inicial del laboratorio. Idempotente.
set -euo pipefail

# Recursos con prefijo lab- o etiqueta harness-lab=<lab>.
# Si algo requiere root: explícalo y sal con exit 1; no uses sudo.

echo "Laboratorio preparado. Lee el README y empieza."
