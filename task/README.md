# task/

Registro de cambios estructurales del vault. Una nota por tarea.

## Formato

Nombre: `TASK-NNN - <título corto>.md`. Plantilla: `templates/Plantilla - Tarea.md`.

```markdown
---
id: TASK-NNN
estado: pendiente | en-curso | hecha | descartada
creada: AAAA-MM-DD
cerrada: AAAA-MM-DD
tipo: estructura | convención | harness | contenido
---

## Objetivo
## Cambios
## Verificación
```

## Vista dinámica

![[Tareas.base]]

## Índice

Respaldo manual para leer el repo fuera de Obsidian. Mantenlo al día al crear o cerrar una tarea.

| ID | Título | Estado |
|---|---|---|
| [[TASK-001 - Corregir errata Escheema]] | Corregir errata `Escheema` → `Esquema` | hecha |
| [[TASK-002 - Unificar MOC]] | Unificar MOC a `00 - MOC <Dominio>.md` | hecha |
| [[TASK-003 - Crear carpeta task]] | Crear `task/` para control de cambios | hecha |
| [[TASK-004 - Reescribir reglamento de agentes]] | Reescribir `AGENTS.md` como reglamento permanente | hecha |
| [[TASK-005 - Plantillas de nota MOC y tarea]] | Plantillas de nota, MOC y tarea | hecha |
| [[TASK-006 - Crear carpeta agents skills]] | Crear `.agents/skills/` | hecha |
| [[TASK-007 - Renombrar agents a claude]] | Renombrar `.agents/` → `.claude/` | hecha |
| [[TASK-008 - Skill vault-check]] | Validador estructural como skill | hecha |
| [[TASK-009 - Corregir hallazgos de vault-check]] | Corregir enlaces rotos y nombres | hecha |
| [[TASK-010 - Permisos de Claude Code]] | Permisos en `.claude/settings.json` | hecha |
| [[TASK-011 - Vista de tareas con Bases]] | Vista `task/Tareas.base` | hecha |
| [[TASK-012 - Formato base de frontmatter y skill]] | Formato base + skill `frontmatter-nota` | hecha |
| [[TASK-013 - Frontmatter de CI-CD]] | Aplicar el formato base a CI-CD | pendiente |
