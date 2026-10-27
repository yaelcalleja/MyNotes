---
id: TASK-011
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Ver las tareas como una tabla dinámica en Obsidian, sin depender solo del índice manual.

## Cambios
- `task/Tareas.base` (core plugin Bases):
  - Filtro: archivos de `task/` con la propiedad `id` (deja fuera `README.md`).
  - Vistas: **Abiertas** (sin `hecha` ni `descartada`), **Por estado** (agrupada por `estado`) y **Todas** (la más reciente primero).
  - Columnas: ID, Tarea, Estado, Tipo, Creada, Cerrada.
- `task/README.md`: la vista se incrusta con `![[Tareas.base]]`. La tabla manual se mantiene como respaldo para leer el repo fuera de Obsidian (la web del remoto no renderiza Bases).

## Verificación
- YAML válido (3 vistas).
- `vault-check`: 0 errores y 0 avisos antes y después.
- Pendiente: abrir `task/Tareas.base` en Obsidian y confirmar que lista TASK-001 a TASK-011.
