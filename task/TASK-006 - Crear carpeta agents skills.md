---
id: TASK-006
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Crear `.agents/skills/` para alojar los procedimientos reutilizables de los agentes.

## Cambios
- `.agents/skills/README.md`: formato de skill (`<nombre>/SKILL.md` con `name` y `description`) e índice vacío.

## Notas
- Claude Code busca skills en `.claude/skills/`. Para que las cargue sin intervención, se puede enlazar con `ln -s ../.agents/skills .claude/skills`.
