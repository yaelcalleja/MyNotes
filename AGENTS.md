|1# AGENTS.md

Repositorio de notas personales de DevSecOps (AWS, CI/CD, Linux) gestionado como **vault de Obsidian** y versionado con Git. El objetivo del trabajo con agentes es optimizar su estructura y navegación en Obsidian, no reescribir el contenido.

## Antes de actuar

1. Lee `docs/ARCHITECTURE.md`: estructura, dominios, convenciones y plugins.
2. Lee `task/README.md`: formato de tareas e índice de cambios previos.

## Flujo de trabajo

1. **Define la tarea** en `task/TASK-NNN - <título>.md` (siguiente número libre) con `estado: en-curso`, y añádela al índice de `task/README.md`.
2. **Ejecuta** el cambio.
3. **Verifica** con la skill `vault-check` (`python3 -I .claude/skills/vault-check/scripts/check-vault.py`), ejecutándola antes y después del cambio: no debe aparecer ningún error nuevo. Revisa también `git status` y anota el resultado en la sección *Verificación* de la tarea.
4. **Cierra** la tarea (`estado: hecha`, `cerrada: <fecha>`) y actualiza el índice.
5. Si el cambio altera la estructura o las convenciones, **actualiza `docs/ARCHITECTURE.md`**.
6. Haz commit solo cuando el usuario lo pida. Haz push solo con indicación explícita.

## Reglas

### Ahorro de tokens
- **No leas notas completas** salvo que la tarea lo exija (p. ej. `frontmatter-nota` lee la nota en curso, de una en una). Para la estructura, usa `ls` y `find`; para ver referencias, usa `grep` sobre líneas concretas.
- Excluye siempre de las búsquedas `.git/`, `.smart-env/` y `.obsidian/plugins/`.

### Privacidad
- `Universidad de Guadalajara/` es privado y está ignorado por Git: **no lo leas ni lo modifiques** sin indicación explícita.
- `.claude/settings.json` bloquea `Read`/`Edit` sobre esa carpeta y `.smart-env/`, pero **no cubre Bash**: exclúyela siempre en `grep -r` (`--exclude-dir`) y `find` (`-prune`).

### Renombrar y mover
- Fuera de Obsidian, `alwaysUpdateLinks` no actúa. Antes de renombrar, busca con `grep` los `[[wikilinks]]` y `![[embeds]]` afectados y actualízalos.
- Usa `git mv` para conservar el historial.
- El plugin `obsidian-git` hace commits automáticos (`vault backup: …`). Agrupa los cambios estructurales en un commit propio para que no se mezclen con un respaldo.

### Convenciones (detalle en `docs/ARCHITECTURE.md` §3)
- Índice de cada dominio: `00 - MOC <Dominio>.md`.
- Cursos secuenciales: prefijo `NN -` y sub-lecciones `NN.N -`.
- Dominios temáticos (AWS): el emoji de la carpeta se repite en el nombre de sus notas.
- Idioma: español, con términos técnicos en inglés.
- Frontmatter: formato base de `docs/ARCHITECTURE.md` §3, aplicado con la skill `frontmatter-nota` (nunca a mano, nunca sin aprobación del diff).
- Notas nuevas: parte de `templates/` (`Plantilla - Nota`, `Plantilla - MOC`, `Plantilla - Tarea`). Tags en minúsculas y kebab-case, con el dominio como primer tag.

### Commits
- Mensaje en español con el formato `Harness: <resumen>` para cambios del harness, y referencia a las tareas (`TASK-NNN`) en el cuerpo.

## Mapa del harness

| Ruta | Propósito |
|---|---|
| `AGENTS.md` | Este reglamento |
| `docs/ARCHITECTURE.md` | Mapa estructural del vault |
| `task/` | Control de cambios (una nota por tarea; vista dinámica en `Tareas.base`) |
| `templates/` | Plantillas de Obsidian (nota, MOC, tarea) |
| `.claude/skills/` | Skills reutilizables para agentes (`<nombre>/SKILL.md`) |
| `.claude/settings.json` | Permisos de Claude Code: lectura libre de estructura, bloqueo de carpetas privadas |
