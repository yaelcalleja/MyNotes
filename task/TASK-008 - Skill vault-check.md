---
id: TASK-008
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Dar a los agentes una red de seguridad automática para los cambios estructurales.

## Cambios
- `.claude/skills/vault-check/SKILL.md` y `scripts/check-vault.py` (Python estándar, solo lectura).
- Comprobaciones: enlaces y embeds rotos o vacíos, dominios sin MOC, notas no alcanzables desde su MOC, nombres (prefijo `NN - ` y emoji de carpeta) y tags kebab-case.
- `AGENTS.md`: el paso *Verifica* del flujo usa `vault-check`.
- Renombrada `TASK-004 - Reescribir AGENTS.md.md` → `TASK-004 - Reescribir reglamento de agentes.md` (el doble `.md` rompía la resolución del enlace).

## Verificación
- Falsos positivos eliminados: marcadores de `templates/`, el doble `.md` y el emoji propio de cada patrón en Solution Architectures.
- Resultado inicial: 21 errores, 6 avisos. Desglose en TASK-009.
