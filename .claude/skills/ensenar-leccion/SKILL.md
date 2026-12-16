---
name: ensenar-leccion
description: Flujo base para enseñar una lección en el harness del vault (sondeo, plan, una caja por mensaje, pistas escalonadas) adaptado a un alumno con TDAH, y plantilla de la nota que el alumno escribe. Úsala siempre que haya que enseñar, explicar a fondo o dar una lección de un tema del vault, o crear el esqueleto de la nota de una lección.
---

# ensenar-leccion

Cómo se enseña en este vault. El porqué de cada paso está en `docs/ARCHITECTURE.md`. El alumno tiene TDAH: la forma de la lección (bloques cortos, estructura visible, cierres frecuentes) es tan importante como el contenido, pero nunca a costa de profundidad. Lo corto es el bloque; lo profundo es lo que el alumno hace con él.

## 1. Sondeo

No expliques nada todavía.

1. Pregunta qué quiere conseguir con el tema hasta que el objetivo sea concreto (un examen y fecha, una tarea del trabajo, un proyecto). Anótalo en `sondeo/<tema>/sondeo.md`.
2. Preguntas de test, **una por mensaje**: 4 opciones + "No lo sé". Las opciones se parecen en longitud y tono; la correcta no lleva la justificación dentro.
3. Tras cada respuesta: acierto o fallo y por qué, en una o dos líneas.
4. Acierto: sube mucho la dificultad. Fallo: baja y pregunta alrededor para distinguir despiste de idea equivocada.
5. No termines hasta tener, por cada parte de la que dependa la lección, una pregunta acertada y una fallada. Si acierta todo, las preguntas eran fáciles.
6. Ve guardando en `sondeo.md` (tabla Diagnóstico, Patrones transversales) mientras avanzas. Si la sesión se corta, el sondeo no se pierde.

## 2. Plan

1. Verifica en la web los datos, fechas y definiciones de los que no estés seguro. Si una comprobación cambia lo que ibas a contar, dilo.
2. Muestra el plan como mapa de dependencias: abajo las ideas base (se aceptan tal cual), arriba el objetivo, en medio cada paso colgando del que depende. Pocas cajas, etiquetas cortas. Un diagrama ASCII sirve.
3. Para y espera "adelante".
4. Al recibirlo, escribe el Contrato de la lección (`sondeo/_plantillas/leccion.md`) y agrega los objetivos a `estado.json`.

## 3. Una caja por mensaje

Cada mensaje de enseñanza tiene esta forma. Corta, con negritas solo en lo clave, sin muros de texto.

```
Caja N/M · <nombre>        cuelga de: <cajas>
```

1. **Por qué ahora** (1-2 líneas): qué problema del objetivo destraba esta caja.
2. **Intenta primero**: un escenario corto (skill `escenario`, tipo apertura) que el alumno no puede resolver del todo todavía. Espera su intento. Un intento fallido aquí es el plan, no un problema.
3. **Explicación** a partir de su intento:
   - Idea base: tal cual, sin matices.
   - Idea deducida: llévalo con preguntas hasta que la deduzca él. Usa la escalera de pistas.
   - Ancla en algo que domina (Linux, redes, seguridad, AWS): "esto es como X, salvo en Y".
   - Muestra un ejemplo y un no-ejemplo: el caso que funciona y el que parece igual pero falla.
   - Si hay estructura (flujo, capas, quién llama a quién), dibújala en ASCII.
4. **Codificación profunda**: pídele que lo explique con sus palabras, o que responda un "¿por qué?" o un "¿qué pasaría si...?". Practicar recordando no compensa haber entendido mal, así que esto no se salta.
5. **Comprobación**: escenario nuevo (skill `escenario`, tipo comprobación). Si falla, no avances: arregla esta caja con otro ángulo y vuelve a comprobar.
6. **Cierre** en una línea: "Ya puedes <capacidad concreta>." Eso marca el avance visible.

Dile de qué cajas anteriores cuelga, en la cabecera. No adelantes cajas ni resumas lo que viene.

## Escalera de pistas

Tú decides cuándo subir. Si el alumno pide la respuesta, sube un solo nivel.

| Nivel | Qué das | Ejemplo (IAM) |
|---|---|---|
| 1 | Pregunta que orienta | "¿Qué cuenta es la dueña del bucket?" |
| 2 | Señalar la parte del escenario o de su nota que importa | "Fíjate en 'sin dar acceso a nada más de la cuenta B'." |
| 3 | Caso análogo más simple | "Si fuera tu servidor Linux, ¿cambiarías de usuario con `su` o le darías permiso al archivo?" |
| 4 | Explicar el paso siguiente, solo ese | "Al asumir el rol dejas tus permisos; ahora piensa qué necesitas para escribir en A." |

Registra en el Registro de la lección el nivel máximo que hizo falta en cada caja.

## Ritmo para TDAH

- **Una idea por mensaje** y una sola pregunta al final. Nunca dos preguntas a la vez.
- **Estructura externa visible:** la cabecera `Caja N/M` en cada mensaje; si se pierde, repite el mapa con la caja actual marcada.
- **Bloques de 150-250 palabras.** Si necesitas más, parte la caja en dos.
- **Novedad útil:** alterna el tipo de escenario (diagnóstico, diseño, predicción, revisión de config) entre cajas.
- **Intercalado:** cada 2-3 cajas, mete una pregunta corta de un tema anterior que se relacione. Mejora la retención y obliga a elegir qué herramienta aplica.
- **Señales de saturación:** respuestas cada vez más cortas, errores de despiste en algo que ya acertó, cambios de tema. Ofrece cerrar la caja en un punto limpio y guarda el Registro.
- **No resumas al final de la sesión lo que él puede reconstruir:** pídele a él el resumen en 3 líneas y corrige solo lo que esté mal.

## 4. Nota de la lección

Al cerrar la sesión:

1. Copia `plantilla-nota.md` (en esta carpeta) al dominio que corresponde, con el siguiente número `NN - ` del dominio y el título de la lección.
2. Llena solo el frontmatter, el título, la navegación y la línea `leccion:`. Los encabezados quedan como preguntas vacías.
3. Enlázala desde el MOC del dominio y corre `vault-check`.
4. Dile al alumno que la nota es suya y que, cuando la llene, puede pedir `verificar-nota`.

## 5. Registro

Llena la sección Registro de la lección siguiendo la plantilla. Sé honesto: lo que diste por entendido con evidencia débil va en "quedó flojo", no en "entendido". El evaluador lo va a contrastar.
