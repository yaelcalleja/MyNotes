---
id: TASK-012
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: harness
---

## Objetivo
Un único formato de encabezado (tags y propiedades) para todas las notas, aplicado con un workflow que exige aprobación por nota.

## Cambios
- Formato base documentado en `docs/ARCHITECTURE.md` §3: `tags`, `aliases`, `tipo`, `estado`, `creada`.
- Skill `.claude/skills/frontmatter-nota/` (`SKILL.md` + `scripts/frontmatter.py`, Python estándar):
  - `--resumen [DOMINIO]`: qué notas no cumplen y por qué.
  - Sin `--apply` = diff propuesto; con `--apply` = escribe.
  - Deduce `tipo`, `estado` y `creada` (primer commit en Git); el agente aporta los tags de tema.
  - Conserva literalmente las propiedades desconocidas; no toca el cuerpo; omite Excalidraw; rechaza la carpeta privada.
- Plantillas de nota y MOC con `tipo` y `estado`.
- `AGENTS.md`: el frontmatter solo se cambia con la skill y con el diff aprobado.

## Verificación
- Simulación sobre las 6 notas de CI-CD, en memoria, sin escribir: cuerpo intacto, resultado idempotente y conforme al formato en las 6.
- Corregido durante la prueba: se perdía la línea en blanco tras el frontmatter.
- `--resumen` del vault: 0/178 notas cumplen (línea base).
- Pendiente (decisión del usuario): permitir `frontmatter.py --resumen` sin confirmación en `.claude/settings.json`; el modo automático no deja al agente cambiar sus propios permisos.
