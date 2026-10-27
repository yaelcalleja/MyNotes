---
id: TASK-007
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Que Claude Code cargue las skills sin enlaces simbólicos: renombrar `.agents/` a `.claude/`.

## Cambios
- `git mv .agents .claude`; actualizadas las referencias en `AGENTS.md`, `docs/ARCHITECTURE.md` y `.claude/skills/README.md`. TASK-006 conserva la ruta original como histórico.
- `.gitignore`: añadido `.claude/settings.local.json` (ajustes locales por máquina).

## Verificación
- `grep -r '\.agents'`: solo aparece en TASK-006 (histórico).
