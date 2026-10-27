---
name: frontmatter-nota
description: Normaliza el encabezado (frontmatter con tags y propiedades) de las notas del vault Dev-Sec-Ops al formato base, nota a nota y con aprobación del usuario antes de escribir. Úsala cuando haya que añadir o corregir tags/propiedades de una nota o de un dominio entero (p. ej. "pon el frontmatter a las notas de CI-CD").
---

# frontmatter-nota

Workflow para dejar cada nota con el **formato base** de frontmatter. El script hace la parte mecánica y el agente solo aporta los tags de tema. **Nunca se escribe sin que el usuario apruebe el diff de esa nota.**

## Formato base

```yaml
---
tags:            # 1.º el dominio (aws | ci-cd | linux), luego 1-4 de tema; minúsculas kebab-case; los MOC añaden `moc`
  - ci-cd
  - git
aliases: []      # nombres alternativos con los que se buscaría la nota
tipo: leccion    # moc | leccion (curso con prefijo NN -) | referencia (nota suelta en la raíz) | nota
estado: en-revision  # borrador (vacía o a medias) | en-revision | completa (la marca el usuario)
creada: 2026-10-16   # fecha del primer commit en Git; no se toca si ya existe
---
```

Se conservan al final, literalmente, las propiedades que no son del formato (p. ej. `notion-id`). El cuerpo de la nota no cambia nunca. Las notas de Excalidraw (`excalidraw-plugin`) se omiten.

## Script

```bash
S=.claude/skills/frontmatter-nota/scripts/frontmatter.py
python3 -I $S --resumen CI-CD                    # qué notas no cumplen y por qué (no escribe)
python3 -I $S "CI-CD/01 - ….md" --tags git,branches   # diff propuesto (simulación)
python3 -I $S "CI-CD/01 - ….md" --tags git,branches --apply   # escribe
```

Opciones: `--tags a,b` (se añaden a los existentes, normalizados y sin duplicados), `--tipo`, `--estado`, `--alias "texto"` (repetible). Sin `--tipo`/`--estado` se deducen: `00 - MOC` → `moc`, prefijo `NN -` → `leccion`, raíz → `referencia`, resto → `nota`; nota vacía → `borrador`, si no → `en-revision`.

## Procedimiento

1. **Tarea:** abre o retoma la tarea del dominio en `task/` (p. ej. TASK-013 para CI-CD), con la lista de notas.
2. **Línea base:** `vault-check` y `frontmatter.py --resumen <DOMINIO>`.
3. **Por cada nota, de una en una:**
   1. Lee la nota (permitido por esta skill, solo la nota en curso).
   2. Elige 1-4 tags de tema reutilizando los que ya existen en el vault (`grep -rh -A6 '^tags:' <DOMINIO>/`) y, si aplica, aliases.
   3. Ejecuta el script **sin `--apply`** y muestra al usuario el diff, con una línea de por qué esos tags.
   4. **Espera la aprobación explícita** (o sus ajustes y repite el paso 3). Sin un "sí" no hay `--apply`.
   5. Ejecuta con `--apply` y marca la nota en la tarea.
4. **Cierre:** `--resumen <DOMINIO>` debe dar N/N, y `vault-check` sin errores nuevos. Cierra la tarea y pide permiso antes del commit.

## Reglas

- Una nota por diff; nunca un `--apply` en lote.
- No inventes `estado: completa`: solo el usuario decide que una nota está terminada.
- No edites el frontmatter a mano: si el script no cubre un caso, detente y propón el cambio en el script.
- `Universidad de Guadalajara/` queda fuera (el script lo rechaza).
