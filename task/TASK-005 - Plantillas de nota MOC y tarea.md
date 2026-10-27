---
id: TASK-005
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Estandarizar la creación de notas con el core plugin Templates.

## Cambios
- `templates/Plantilla - Nota.md`, `Plantilla - MOC.md` y `Plantilla - Tarea.md`.
- `.obsidian/templates.json`: carpeta `templates`, fecha `YYYY-MM-DD`.
- `.obsidian/app.json`: `templates/` en `userIgnoreFilters` (fuera de búsqueda y grafo).
- Frontmatter alineado con el uso real: `tags` en lista, minúsculas y kebab-case, con el dominio como primer tag y `moc` en índices; `aliases`; y la propiedad nueva `creada`.

## Verificación
- Revisión del frontmatter existente: 26/186 notas lo tienen; claves `tags` (24) y `aliases` (14).
- Pendiente: probar en Obsidian *Insertar plantilla* (Ctrl+P → "Templates: Insert template").
