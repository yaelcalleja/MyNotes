---
name: vault-check
description: Valida la estructura del vault Dev-Sec-Ops (enlaces rotos, MOC por dominio, notas no alcanzables desde su MOC, convenciones de nombres y tags). Úsala antes y después de cualquier cambio estructural (renombrar, mover, crear o borrar notas) y para comprobar el cierre de una lección del harness.
---

# vault-check

Script de solo lectura que recorre el vault sin volcar el contenido de las notas al contexto: solo imprime el informe.

## Uso

```bash
python3 -I .claude/skills/vault-check/scripts/check-vault.py            # informe completo (15 por categoría)
python3 -I .claude/skills/vault-check/scripts/check-vault.py --max 0     # sin límite
python3 -I .claude/skills/vault-check/scripts/check-vault.py --solo enlaces moc
python3 -I .claude/skills/vault-check/scripts/check-vault.py --json      # salida para procesar
```

Código de salida: `1` si hay errores, `0` si solo hay avisos o nada.

## Categorías

| Categoría | Nivel | Qué detecta |
|---|---|---|
| `enlaces` | error | `[[wikilinks]]`, `![[embeds]]` y `[texto](ruta)` internos que no resuelven; enlaces vacíos `[[\|alias]]` |
| `moc` | error | Dominio (carpeta de primer nivel) sin `00 - MOC <Dominio>.md` |
| `huerfanas` | aviso | Notas del dominio no alcanzables siguiendo enlaces desde su MOC |
| `nombres` | aviso | Curso secuencial sin prefijo `NN - `; nota que no empieza con el emoji de su carpeta |
| `tags` | aviso | Tags de frontmatter que no son minúsculas kebab-case |

## Alcance

- Ignora `.git/`, `.obsidian/`, `.smart-env/`, `.trash/` y `.claude/`.
- `templates/`, `sondeo/` y `labs/` no se validan (marcadores y archivos del harness) ni cuentan como dominios; `docs/` tampoco es dominio.
- `Universidad de Guadalajara/` (privado) **no se lee**; sus nombres de archivo solo cuentan como destinos de enlace.
- Exento de la regla del emoji: `🏗️ Solution Architectures (Esquema)` (cada patrón lleva su propio emoji). Para añadir excepciones, edita `EMOJI_EXEMPT` en el script.
- No valida encabezados (`[[nota#sección]]`), solo que la nota exista.

## Procedimiento en un cambio

1. Ejecuta el script **antes** del cambio y guarda el número de errores y avisos.
2. Haz el cambio.
3. Ejecútalo **después**: no debe aparecer ningún error nuevo. Si el cambio fue el cierre de una lección, anota ambos resultados en el Registro de la lección.
