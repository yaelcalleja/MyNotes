---
name: escenario
description: Construye escenarios de transferencia (GRASPS) que ponen al alumno ante un problema técnico realista en lugar de pedirle repetir lo enseñado, y califica su respuesta con la rúbrica SOLO calibrada. Úsala para abrir o comprobar una caja de lección, para evaluar un objetivo, o cuando pidan "ponme un caso", "pregúntame algo difícil" o practicar para un examen.
---

# escenario

Una pregunta que se responde repitiendo la explicación mide memoria, no comprensión. Un escenario mide si el alumno puede **usar** la idea en una situación que no ha visto, elegir entre alternativas plausibles y justificar. Esta skill lo construye y lo califica.

## Cuándo y de qué tipo

| Uso | Quién | Objetivo del escenario |
|---|---|---|
| Apertura de caja | profesor | Que lo intente antes de la explicación; puede fallar |
| Comprobación de caja | profesor | Confirmar que la caja quedó antes de avanzar |
| Evaluación | evaluador | Producir la evidencia del contrato en un contexto distinto al de la lección |
| Práctica de examen | ambos | Formato de la certificación (ver Modo examen) |

## Construcción (GRASPS adaptado a técnico)

1. **Meta**: qué tiene que lograr (no qué concepto usar).
2. **Rol**: quién es en la situación (sysadmin, arquitecto, el de seguridad, el que hereda el sistema de otro). Situaciones ficticias pero creíbles; nunca datos reales de su empresa.
3. **Audiencia**: a quién le responde (equipo, auditor, jefe que pide costos). Cambia qué justificación cuenta.
4. **Situación**: el contexto con **restricciones reales** (presupuesto, sin downtime, sin root, una región, cumplimiento) y algún dato irrelevante, como en la vida real.
5. **Producto**: lo que entrega. Siempre incluye una decisión **y** su justificación. Formatos: diagnóstico, diseño, predicción, revisión de config, comando o policy.
6. **Estándares**: los criterios con los que se califica, sacados de la `evidencia` del objetivo en `estado.json` o del contrato. No se los muestras al alumno; son para ti.

## Reglas

- **Contexto nuevo.** Si estás comprobando o evaluando, el escenario no puede ser el de la lección con otros nombres: cambia el dominio de aplicación (otro servicio, otra capa, otra escala) manteniendo la idea de fondo. El evaluador revisa el Registro para no repetir.
- **Sin pistas en el enunciado.** No nombres el concepto que se evalúa ni uses sus palabras clave. "Usa una SCP para..." regala la respuesta; "Ningún equipo debe poder crear recursos fuera de us-east-1, ni siquiera los administradores de cada cuenta" no.
- **Alternativas plausibles.** Debe haber al menos dos caminos que un alumno con comprensión parcial elegiría. El error típico del sondeo (Patrones transversales) es la mejor fuente.
- **Pide el porqué y el descarte.** Cierra siempre con "justifica" y "¿qué descartaste y por qué?". La relación entre piezas es lo que mide SOLO.
- **Corto.** Máximo unas 120 palabras de enunciado. Si necesitas más contexto, un bloque de config o un diagrama, no prosa.
- **Uno a la vez.** Un objetivo principal por escenario; dos solo si el objetivo es justamente relacionarlos.
- **Respuesta abierta** salvo Modo examen.

## Tipos para variar

| Tipo | Forma | Ejemplo de apertura |
|---|---|---|
| Diagnóstico | Algo falla; encuentra la causa | "El ASG tiene 3 instancias 'healthy' y la app responde 502..." |
| Diseño | Elige arquitectura bajo restricciones | "Necesitas que on-prem lea S3 por DX sin salir a internet..." |
| Predicción | ¿Qué pasa si...? | "Si cambias este `WantedBy` y reinicias sesión, ¿qué ves y por qué?" |
| Revisión | Encuentra el error en esta config | Policy JSON, unit file, Dockerfile, workflow YAML |
| Trade-off | Dos opciones válidas; cuál y a qué costo | "Lazy loading o write-through para el catálogo de precios..." |

## Ejemplo: mal y bien

Objetivo: `iam-rol-vs-resource-based`.

- Mal (repetición): "¿Qué pasa con tus permisos cuando asumes un rol?"
- Mal (pista): "Usando una bucket policy, permite que la cuenta A copie a la B."
- Bien: "Eres el de plataforma. Un job en la cuenta Ventas (A) debe copiar cada noche un archivo de su bucket a un bucket de Auditoría (B). Auditoría exige que nadie de Ventas tenga acceso a nada más en B. Tu compañero propone que el job asuma un rol en B. ¿Funciona? Propón el diseño, justifícalo y di qué descartaste."

## Calificar

Usa `rubrica-solo.md` (en esta carpeta): identifica el nivel, cita la frase de la respuesta que lo justifica y compara con los ejemplos calibrados. Aprobado = relacional o abstracto. Ante la duda entre dos niveles, el inferior.

Para el profesor: si no llega a relacional en una comprobación, no avances; arregla la caja.
Para el evaluador: registra nivel y escenario en `historial`.

## Modo examen

Solo para práctica de certificaciones (por ejemplo SAA-C03):

- Formato de la certificación: enunciado de escenario, 4 opciones (o 5 con dos correctas si el examen lo usa), una más "No lo sé" en práctica.
- Opciones parejas en longitud, tono y especificidad; la correcta sin justificación dentro; distractores que serían correctos en otro contexto.
- Tras responder: correcto o no, y por qué cae cada distractor (refuerza la técnica de descarte).
- No uses preguntas reales filtradas del examen (violan el acuerdo de certificación).
