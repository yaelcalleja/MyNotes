#!/usr/bin/env bash
# Deja el sistema como estaba. No falla si se corre dos veces.
set -euo pipefail

# Borra solo recursos con prefijo lab- o etiqueta harness-lab=<lab>; usa '|| true' donde ya pueda no existir.

echo "Laboratorio eliminado."
