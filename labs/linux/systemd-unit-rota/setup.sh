#!/usr/bin/env bash
# Crea el servicio de usuario lab-latido en su estado inicial. Idempotente.
set -euo pipefail

if ! systemctl --user show-environment >/dev/null 2>&1; then
  echo "No hay systemd de usuario en esta sesión (systemctl --user no responde). Abre una sesión normal en el Arch." >&2
  exit 1
fi

UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
LAB_DIR="$HOME/.local/share/lab-latido"
UNIT="lab-latido.service"

systemctl --user disable --now "$UNIT" >/dev/null 2>&1 || true
rm -f "$UNIT_DIR/default.target.wants/$UNIT" "$UNIT_DIR/multi-user.target.wants/$UNIT"
mkdir -p "$UNIT_DIR" "$LAB_DIR"
rm -f "$LAB_DIR/ultimo"

cat > "$LAB_DIR/latido.sh" <<'SCRIPT'
#!/usr/bin/env bash
destino="$HOME/.local/share/lab-latido/ultimo"
while true; do
  date +%s > "$destino"
  sleep 5
done
SCRIPT
chmod 644 "$LAB_DIR/latido.sh"

cat > "$UNIT_DIR/$UNIT" <<'UNITFILE'
[Unit]
Description=Lab: latido cada 5 segundos para monitoreo

[Service]
ExecStart=.local/share/lab-latido/latido.sh
Restart=on-failure

[Install]
WantedBy=multi-user.target
UNITFILE

systemctl --user daemon-reload
systemctl --user enable "$UNIT" >/dev/null 2>&1 || true
systemctl --user start "$UNIT" >/dev/null 2>&1 || true

echo "Laboratorio preparado: lab-latido.service (usuario). Lee el README y empieza."
