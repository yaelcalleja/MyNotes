#!/usr/bin/env bash
# Verifica el estado final. Una línea PASS/FAIL por criterio. exit 0 solo si todo pasa.
set -uo pipefail

fallos=0
pass() { printf 'PASS  %s\n' "$1"; }
fail() { printf 'FAIL  %s\n' "$1"; fallos=$((fallos + 1)); }

# Ejemplo:
# if <condición sobre el estado real>; then pass "<criterio>"; else fail "<síntoma, no solución>"; fi

echo
if [ "$fallos" -eq 0 ]; then echo "Resultado: todo en verde"; exit 0; fi
echo "Resultado: $fallos criterio(s) en rojo"; exit 1
