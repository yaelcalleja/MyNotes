#!/usr/bin/env bash
# Verifica lab-latido. Una línea PASS/FAIL por criterio; exit 0 solo si todo pasa.
set -uo pipefail

UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
LAB_DIR="$HOME/.local/share/lab-latido"
UNIT="lab-latido.service"

fallos=0
pass() { printf 'PASS  %s\n' "$1"; }
fail() { printf 'FAIL  %s\n' "$1"; fallos=$((fallos + 1)); }

# 1. Sigue siendo servicio de usuario
if [ -f "$UNIT_DIR/$UNIT" ] && [ ! -e "/etc/systemd/system/$UNIT" ]; then
  pass "el unit vive en el directorio de usuario"
else
  fail "el unit no está en $UNIT_DIR o se movió a nivel sistema"
fi

# 2. El script existe y se puede ejecutar
if [ -f "$LAB_DIR/latido.sh" ] && [ -x "$LAB_DIR/latido.sh" ]; then
  pass "el script del latido se puede ejecutar"
else
  fail "el script del latido no se puede ejecutar como programa"
fi

# 3. El unit pasa la validación de systemd
if systemd-analyze --user verify "$UNIT_DIR/$UNIT" >/dev/null 2>&1; then
  pass "el unit file pasa la validación de systemd"
else
  fail "systemd considera inválido el unit file"
fi

# 4. Arranca al iniciar sesión (instalado en el target que el manager de usuario alcanza)
if [ -L "$UNIT_DIR/default.target.wants/$UNIT" ] && systemctl --user is-enabled --quiet "$UNIT"; then
  pass "el servicio queda instalado para arrancar al iniciar sesión"
else
  fail "el servicio no arrancaría solo al iniciar sesión"
fi

# 5. Está corriendo ahora
if systemctl --user is-active --quiet "$UNIT"; then
  pass "el servicio está activo"
else
  fail "el servicio no está activo"
fi

# 6. Resultado: el latido es reciente
if [ -f "$LAB_DIR/ultimo" ]; then
  ahora=$(date +%s)
  ultimo=$(cat "$LAB_DIR/ultimo" 2>/dev/null || echo 0)
  if [[ "$ultimo" =~ ^[0-9]+$ ]] && [ $((ahora - ultimo)) -le 15 ]; then
    pass "el latido tiene menos de 15 s"
  else
    fail "el latido existe pero está viejo o mal formado"
  fi
else
  fail "no existe el archivo del latido"
fi

echo
if [ "$fallos" -eq 0 ]; then echo "Resultado: todo en verde"; exit 0; fi
echo "Resultado: $fallos criterio(s) en rojo"; exit 1
