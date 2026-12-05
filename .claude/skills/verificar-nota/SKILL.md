---
name: verificar-nota
description: Verifica una nota del vault Dev-Sec-Ops contra fuentes reales (documentación oficial de AWS, Docker, GitHub, etc.), corrige solo lo que esté mal, desactualizado o que induzca a error, y reporta cada cambio con el artículo que lo respalda. Úsala cuando pidan revisar, corregir, validar, "fact-checkear" o comprobar si una nota "está bien", o preparar notas para el examen (p. ej. AWS SAA), aunque no digan "verificar". No sirve para añadir temas nuevos ni para reescribir la nota.
---

# verificar-nota

Las notas son apuntes de estudio para certificaciones (sobre todo **AWS Solutions Architect Associate, SAA-C03**). El objetivo es que lo que el usuario memorice sea **verdad hoy y sirva en el examen**, sin perder su forma de escribir. Una nota corregida de más vale menos que una corregida de menos: si el usuario deja de reconocer su nota, deja de estudiarla.

## Workflow

### 1. Leer la nota
Lee la nota completa. Haz una lista mental (o en borrador) de las **afirmaciones verificables**: cifras (%, límites, IOPS, tamaños, tiempos), alcances (Global / Regional / AZ), qué soporta o no un servicio, comparaciones ("el más barato", "más rápido que"), y los "Trampa (Exam Hint)". Las casillas de **Alcance** también son afirmaciones: si las dos están vacías o la marcada es incorrecta, es un error.

No es verificable (y no se toca): opiniones, analogías ("pagar la renta"), mnemotecnias, el tono.

### 2. Buscar fuentes reales
Por cada afirmación dudosa o con datos concretos, busca con WebSearch y **lee la página** (WebFetch o el agente `web-fetch`); el snippet del buscador no basta para justificar un cambio, porque a menudo está desactualizado o fuera de contexto.

Orden de preferencia de fuentes:
1. **Documentación oficial**: `docs.aws.amazon.com` (User Guides), páginas de producto, **FAQ** y **pricing** de `aws.amazon.com`; para otros dominios, `docs.docker.com`, `docs.github.com`, man pages, etc.
2. **Anuncios oficiales** (`aws.amazon.com/about-aws/whats-new/`, AWS News Blog) para saber *desde cuándo* cambió algo.
3. **Guía oficial del examen** (SAA-C03 exam guide) para decidir si algo es relevante para el examen.

Fuentes de terceros (blogs, cursos, cheat sheets) solo como pista para encontrar la oficial; no justifican un cambio por sí solas.

Agrupa búsquedas: una página de User Guide o FAQ suele cubrir varias afirmaciones a la vez.

Las páginas de **pricing** de AWS cargan las tablas con JavaScript y suelen llegar vacías. Para precios, usa la FAQ o la página del producto (traen los % de ahorro) o el anuncio de What's New del cambio de precio.

### 3. Contrastar
Clasifica cada afirmación verificada:

| Veredicto | Qué hacer |
|---|---|
| ✅ Correcta (aunque simplificada) | Nada. Simplificar es válido si no lleva a contestar mal en el examen. |
| ❌ Incorrecta | Corregir. |
| 🕰️ Desactualizada | Corregir al estado actual. Si el examen aún podría preguntar la versión vieja, dilo en el reporte. |
| ⚠️ Imprecisa / induce a error | Corregir solo si la imprecisión haría fallar una pregunta (p. ej. "50% más barato" cuando solo lo son las peticiones y el almacenamiento cuesta más). |
| ❓ No verificable | No tocar; reportarla. |

### 4. Corregir lo mínimo
- Edita con `Edit`, frase a frase. Nunca reescribas la nota con `Write`.
- Cambia **solo el fragmento incorrecto** y conserva todo lo demás: emojis, estructura (Concepto / Alcance / Keywords / Trampa), tablas, negritas, casillas `- [ ]` de estudio (no las marques), errores de ortografía o acentos, spanglish. La informalidad es intencional.
- Escribe la corrección **en la misma voz** que la nota: corta, directa, informal. Nada de párrafos de documentación.
- Después de cada cambio, relee la nota completa: si otra parte (sobre todo la Trampa o el Concepto) dice lo mismo que corregiste o ahora lo contradice, corrígela también. Una nota que se contradice confunde más que una con un error.
- Si falta algo y esa ausencia hace que la nota sea falsa (p. ej. "hay 4 tipos" cuando hay más), arréglalo con lo mínimo para que deje de ser falsa.
- **Huecos dentro del mismo tema:** si la nota ya trata algo pero le falta un dato que es parte directa de eso (el % de descuento de una opción que da para las demás, las variantes o clases de un servicio que solo menciona de pasada), añádelo en una línea con el mismo estilo, **siempre que ninguna otra nota del vault lo cubra** (búscalo con `grep -ril` en la carpeta del dominio antes de añadir). Si otra nota ya lo cubre, no lo dupliques: menciónalo en el reporte. Un dato a medias se estudia mal y el examen pregunta justo esas comparaciones.
- Temas nuevos que la nota no toca (otro servicio, otra opción que nunca menciona) **no** son tarea de esta skill: déjalos en "Ojo para el examen".
- No toques el frontmatter (eso es de `frontmatter-nota`) ni notas de `Universidad de Guadalajara/`.
- Los cambios se aplican directo, sin pedir aprobación: el vault está en Git y el reporte del paso 5 dice exactamente qué cambió, así que el usuario puede revertir lo que no le guste.

### 5. Dejar las fuentes en la nota
Al final de la nota, añade (o amplía, si ya existe) una sección con los artículos que **respaldan algo de la nota**: los de los cambios y los que confirmaron afirmaciones importantes. Así el usuario puede ir a la fuente cuando estudie. Formato:

```markdown

---
🔗 **Fuentes**
- [Título del artículo](URL)
```

Deja siempre una línea en blanco antes del `---`: si queda pegado a la última línea de texto, Markdown convierte esa línea en un título. Sin duplicados, sin comentarios extra y sin fecha. Si la nota ya tiene enlaces propios en otra parte, no los muevas.

### 6. Informar
Termina con este reporte en el chat:

```markdown
## Verificación: <nombre de la nota>

### Cambios
| # | Antes | Después | Por qué | Fuente |
|---|---|---|---|---|
| 1 | "texto original" | "texto nuevo" | ❌ Incorrecta: <una línea> | [Título del artículo](URL) — sección |

### Verificado sin cambios
- <afirmación> — [fuente](URL)

### No pude verificar
- <afirmación> — <por qué>

### Ojo para el examen
- <solo si la realidad actual y lo que suele preguntar el examen difieren>
```

Cada fila de **Cambios** necesita su fuente con URL. Si no tienes fuente para un cambio, no lo hagas: pásalo a "No pude verificar".

## Varias notas
Si piden una carpeta o varias notas, ve **una por una** (leer → verificar → corregir → reportar) y al final da un resumen con el número de cambios por nota.
