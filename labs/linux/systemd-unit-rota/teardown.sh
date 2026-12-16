#!/usr/bin/env bash
# Elimina lab-latido. No falla si se corre dos veces.
set -euo pipefail

UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
UNIT="lab-latido.service"

systemctl --user disable --now "$UNIT" >/dev/null 2>&1 || true
rm -f "$UNIT_DIR/$UNIT" \
      "$UNIT_DIR/default.target.wants/$UNIT" \
      "$UNIT_DIR/multi-user.target.wants/$UNIT"
rm -rf "$HOME/.local/share/lab-latido"
systemctl --user daemon-reload >/dev/null 2>&1 || true
systemctl --user reset-failed "$UNIT" >/dev/null 2>&1 || true

echo "Laboratorio eliminado."
