---
id: TASK-010
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Que la regla de privacidad y la de ahorro de tokens no dependan solo de que el agente las cumpla.

## Cambios
- `.claude/settings.json` (versionado):
  - **allow** (sin confirmación): `ls`, `find`, `grep`, `git status|log|diff` y `check-vault.py`.
  - **deny**: `Read` y `Edit` sobre `**/Universidad de Guadalajara/**` y `**/.smart-env/**`.
- `AGENTS.md` y `docs/ARCHITECTURE.md` actualizados.

## Verificación
- JSON válido: 7 allow, 4 deny. No está ignorado por Git.
- Prueba: `Read` de un archivo inexistente en `Universidad de Guadalajara/` → "denied by your permission settings" (el bloqueo actúa antes de comprobar si el archivo existe; no se expuso contenido).

## Limitación conocida
- Las reglas `Read`/`Edit` no cubren Bash: un `grep -r .` o un `cat` sobre la carpeta privada seguiría leyéndola. Mitigación actual: la regla de `AGENTS.md` de excluirla siempre (`--exclude-dir`, `-prune`); `vault-check` ya la excluye.
- Para un bloqueo total se puede activar el sandbox de Bash con `sandbox.filesystem.denyRead`. Cambia el comportamiento de todos los comandos, así que queda como decisión aparte.
