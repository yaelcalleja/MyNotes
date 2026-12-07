---
name: complementar-nota
description: Complementa las notas de estudio del vault Dev-Sec-Ops (sobre todo AWS SAA-C03) con lo que les falta para el examen, respaldado por fuentes oficiales y en la voz del usuario. Rellena los marcadores "[colocar exam hint con skill de complementacion]", añade a una nota los datos o subtemas del examen que no menciona, y escribe notas vacías o nuevas siguiendo la plantilla de su carpeta. Úsala cuando pidan completar, complementar, rellenar o "ponerle lo que le falta" a una nota, escribir una nota vacía, crear la nota de un servicio que falta, o preparar notas para el examen añadiendo contenido, aunque no digan "complementar". No sirve para corregir errores (eso es verificar-nota) ni para tocar diagramas.
---

# complementar-nota

Las notas del vault son apuntes para certificaciones (sobre todo **AWS Solutions Architect Associate, SAA-C03**). `verificar-nota` ya se aseguró de que lo que dicen sea verdad; esta skill se encarga de **lo que no dicen y el examen sí pregunta**. El objetivo es que el usuario no se lleve sorpresas en el examen, sin convertir sus apuntes en documentación: si la nota deja de sonar a él, deja de estudiarla.

Hay tres trabajos, y una misma petición puede tocar varios:

| Trabajo | Cuándo | Resultado |
|---|---|---|
| **A. Rellenar marcador** | La nota tiene `- [colocar exam hint con skill de complementacion]` | El marcador se reemplaza por 1-3 Trampas reales del examen sobre ese servicio |
| **B. Temas faltantes** | La nota existe pero le faltan datos o subtemas que el examen pregunta | Líneas nuevas en la sección que corresponde |
| **C. Nota vacía o nueva** | El archivo está vacío, o el servicio del examen no tiene nota | Nota escrita con la plantilla de su carpeta y enlazada desde el MOC |

## Qué no se toca

- **Diagramas**: notas de Excalidraw (`excalidraw-plugin` en el frontmatter) y todo `🏗️ Solution Architectures (Esquema)/`, más `Caching Patterns (Estrategias).md`. Son solo lectura: si ves algo que falta, coméntalo en el reporte.
- `Universidad de Guadalajara/` (privado).
- El frontmatter (es de `frontmatter-nota`).
- Lo que ya está escrito. Esta skill **añade**; si al leer ves algo incorrecto, no lo arregles aquí: anótalo en el reporte como "para verificar-nota".

## Workflow

### 1. Encontrar el trabajo
Si piden un dominio o "todo", lista lo pendiente con el script (solo lee):

```bash
python3 -I .claude/skills/complementar-nota/scripts/pendientes.py "AWS Certified Solutions Architect Associate"
```

Da los marcadores de Exam Hint, las notas vacías y las notas sin sección de Trampa, saltándose diagramas. Para servicios sin nota (trabajo C), compáralo con la lista de servicios "in scope" de la guía oficial del examen (ver paso 2).

### 2. Saber qué pregunta el examen
Antes de escribir, ten claro qué del servicio entra en el examen. Fuentes, en este orden:

1. **Guía oficial del examen SAA-C03** (`docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/`): dominios, tareas y la lista de servicios in scope / out of scope. Un servicio out of scope no merece nota nueva.
2. **Documentación oficial** (User Guides, FAQ, páginas de producto) para cada dato que vayas a escribir. Lee la página (WebFetch o el agente `web-fetch`); el snippet del buscador no basta.
3. Anuncios oficiales (What's New, AWS News Blog) para saber si algo se descontinuó o cambió.

Cursos y blogs (Maarek, Tutorials Dojo) solo como pista de qué suele preguntarse; nunca como fuente de un dato.

Pregúntate por cada candidato: *¿esto decide la respuesta de alguna pregunta típica?* Comparaciones entre servicios parecidos, límites que cambian la respuesta (15 min, 400 KB, 5 TB…), qué servicio usar para X, qué NO hace un servicio, costes relativos. Si no decide nada, no entra.

### 3. Escribir

**Antes de añadir cualquier cosa**, busca si otra nota del dominio ya lo cubre:

```bash
grep -ril "<término>" "AWS Certified Solutions Architect Associate"
```

Si ya está en otra nota, no lo dupliques: como mucho, una línea que remita a ella con `[[nombre de la nota]]`.

**Voz**: corta, directa, informal, spanglish incluido, como el resto de la nota. Copia el formato de las líneas vecinas (checkbox `- [ ] **Título -** texto`, viñetas con emoji, negritas). Las casillas nuevas van sin marcar.

**A. Marcador de Exam Hint** — reemplaza la línea del marcador (solo esa) por 1-3 viñetas. Una buena Trampa es un escenario + la respuesta + por qué las otras opciones fallan, o la confusión típica entre dos servicios:

```markdown
- **CloudTrail vs Config -** "¿Quién borró la tabla?" → CloudTrail. "¿Cómo estaba configurado el SG antes?" → Config.
```

Si el servicio está descontinuado o cerrado a clientes nuevos, la Trampa puede ser justo eso ("si sale como opción, ojo: ya no acepta clientes nuevos").

**B. Temas faltantes** — añade en la sección donde encajaría (Keywords si es un concepto, Trampa si es un truco de examen). Como máximo 5 añadidos por nota por pasada: más que eso cambia la nota y el usuario deja de reconocerla. Si hay más candidatos, elige los que más deciden respuestas y lista el resto en el reporte.

**C. Nota vacía o nueva** — copia la estructura de las notas hermanas de la misma carpeta (normalmente `> 💡 Concepto` / `🌍 Alcance` con casillas / `🔑 Keywords (Gatillos)` / `☠️ La Trampa (Exam Hint)`). Una nota nueva:
- se llama `<emoji de la carpeta> <Nombre del servicio>.md`, en la carpeta del tema;
- se enlaza desde `00 - MOC AWS Certified Solutions Architect Associate.md` con `[[nombre]]` junto a las notas de su mismo tema;
- queda en tamaño de las hermanas (no más de ~20 líneas de contenido).

Después de crear notas, corre `vault-check` (`python3 -I .claude/skills/vault-check/scripts/check-vault.py --solo enlaces huerfanas`) y arregla lo que sea tuyo.

Edita con `Edit` (o un script de reemplazo exacto); usa `Write` solo para notas vacías o nuevas.

### 4. Fuentes en la nota
Al final de la nota, añade o amplía la sección de fuentes con los artículos que respaldan lo que añadiste (sin duplicados ni comentarios):

```markdown

---
🔗 **Fuentes**
- [Título del artículo](URL)
```

Deja una línea en blanco antes del `---` (si no, Markdown convierte la línea anterior en título). Si la nota ya tiene la sección, añade debajo; no crees otra.

### 5. Informar

```markdown
## Complemento: <nombre de la nota>

### Añadido
| # | Tipo | Qué añadí | Por qué entra en el examen | Fuente |
|---|---|---|---|---|
| 1 | Exam Hint / Tema / Nota nueva | "texto añadido" | <una línea> | [Título](URL) |

### Lo dejé fuera
- <candidato> — <ya está en [[otra nota]] / no decide respuestas / out of scope / no encontré fuente>

### Para verificar-nota
- <algo que parece incorrecto en lo que ya estaba>
```

Cada fila de **Añadido** necesita fuente con URL; si no la tienes, no lo añadas.

## Varias notas
Ve una por una (leer → decidir → escribir → reportar). Al terminar una tanda: un commit solo con esas notas (sin mezclar otros cambios sin commitear del usuario) y un resumen con cuántas cosas se añadieron por nota. Los cambios se aplican directo, sin pedir aprobación: el vault está en Git y el reporte dice exactamente qué se añadió.
