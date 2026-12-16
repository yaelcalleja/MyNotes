# Arquitectura del harness de aprendizaje

Este documento explica cómo está construido el harness y por qué. Cada decisión cita la evidencia que la sostiene. Si una regla de `CLAUDE.md` parece arbitraria, la razón está aquí.

## 1. El problema que resuelve

Un modelo de lenguaje, usado sin diseño, es un mal tutor por defecto: está entrenado para dar respuestas completas, tiende a validar al usuario y olvida todo al cerrar la sesión. Eso choca con cómo aprende un humano:

| Riesgo de la IA | Efecto en el alumno | Contramedida en el harness |
|---|---|---|
| Da la respuesta completa | El alumno rinde en la práctica y falla solo (muleta) | Pistas escalonadas, problema antes que explicación |
| Ayuda siempre disponible | El alumno trabaja por debajo de su zona de desarrollo | Las pistas las decide el profesor, no se piden a voluntad |
| Se califica a sí misma | Sobreestima lo aprendido | Evaluador separado, con rúbrica y evidencia objetiva |
| Olvida entre sesiones | Repite o salta temas | Estado externo en `sondeo/` |
| Inventa datos | El alumno aprende algo falso | Verificación en documentación oficial y notas propias como base |

## 2. Componentes

```
                 ┌──────────────────────────────┐
                 │          sondeo/<tema>/       │
                 │ sondeo.md  estado.json        │
                 │ lecciones/<fecha>-<slug>.md   │
                 └──────▲──────────────▲─────────┘
        escribe contrato│              │ lee contrato + registro
        y registro      │              │ escribe calificación y cajas
                 ┌──────┴─────┐  días  ┌┴────────────┐
                 │  profesor  │ ─────► │  evaluador  │
                 └──────┬─────┘ después└──────┬──────┘
          skills:       │                     │  skills:
          ensenar-leccion, escenario,          escenario, laboratorio
          laboratorio   │                     │
                 ┌──────▼─────────────────────▼──────┐
                 │  notas del vault (las escribe el  │
                 │  alumno)  +  labs/ (check.sh)     │
                 └───────────────────────────────────┘
```

- **`sondeo/`** es la memoria del harness. Cada sesión empieza leyéndolo. `estado.json` guarda los objetivos de aprendizaje; el profesor puede agregarlos, solo el evaluador puede moverlos de caja o marcarlos como dominados.
- **`profesor`** enseña. Antes de enseñar escribe un *contrato* (objetivos y qué evidencia demostraría cada uno); al terminar escribe un *registro* (qué explicó, qué corrigió, qué dio por entendido).
- **`evaluador`** trabaja días después, en contexto separado, sin ver la conversación del profesor. Solo lee contrato y registro, plantea escenarios nuevos o laboratorios, y califica.
- **Skills**: `ensenar-leccion` (flujo y plantilla), `escenario` (preguntas de transferencia y rúbrica), `laboratorio` (práctica verificable).

## 3. Decisiones y evidencia

### 3.1 Tutor con restricciones, no chatbot abierto

- Kestin et al. (2025, *Scientific Reports*, Harvard, N=194): un tutor de IA diseñado con buenas prácticas pedagógicas produjo más del doble de aprendizaje que una clase de aprendizaje activo. El tutor tenía las soluciones correctas cargadas y solo podía revelar un paso por mensaje. https://doi.org/10.1038/s41598-025-97652-6
- Bastani et al. (2025, *PNAS*, ~1000 estudiantes): con un ChatGPT sin restricciones, los alumnos rindieron mejor en la práctica pero 17% peor en el examen sin IA; la versión con salvaguardas eliminó casi todo el daño. Los alumnos con IA además sobreestimaban lo aprendido. https://doi.org/10.1073/pnas.2422633122
- Bastani, Poulidis y Bastani (estudio con clubes de ajedrez): con ayuda de IA a demanda, la ganancia fue de 30% contra 64% con ayuda controlada.

**En el harness:** el profesor no da respuestas completas; usa una escalera de pistas que él controla; se apoya en las notas del alumno y en documentación oficial (equivalente a "cargar las soluciones").

### 3.2 Problema antes que explicación (productive failure)

- Sinha y Kapur (2021, *Review of Educational Research*), metaanálisis de 53 estudios: intentar resolver antes de recibir la instrucción supera a la secuencia inversa en comprensión conceptual y transferencia, siempre que el alumno tenga conocimiento previo suficiente para intentarlo. https://doi.org/10.3102/00346543211019105

**En el harness:** cada caja abre con un escenario. El sondeo confirma antes que el alumno tiene la base para intentarlo; si no la tiene, la caja se baja a una idea más básica.

### 3.3 Comprobar con escenarios, no con repetición

- Understanding by Design (Wiggins y McTighe): la comprensión se evidencia cuando el alumno aplica lo aprendido a una situación nueva y justifica su razonamiento. Un problema que trae pistas de cómo resolverse no mide aplicación. GRASPS es la plantilla para construir esas tareas.
- Dunlosky et al. (2013, *Psychological Science in the Public Interest*): las pruebas que exigen generar la respuesta son más eficaces que las de reconocimiento.

**En el harness:** la skill `escenario` construye situaciones nuevas (GRASPS), de respuesta abierta para aprender. La opción múltiple 4+1 queda para el sondeo y para practicar exámenes de certificación.

### 3.4 Medir profundidad con SOLO

- Taxonomía SOLO (Biggs y Collis, 1982): clasifica una respuesta por cuánto relaciona sus partes: preestructural, uniestructural, multiestructural, relacional, abstracta extendida.

**En el harness:** un objetivo pasa la evaluación con nivel **relacional** o superior. Multiestructural (sabe las piezas pero no las conecta) no pasa. Esto encaja con el patrón ya detectado en el sondeo de SAA-C03: "sabe la mecánica de las piezas pero no siempre conecta".

### 3.5 Evaluar con retraso y espaciar

- Bjork y Bjork (2020), distinción aprendizaje/desempeño: el rendimiento inmediato no mide el aprendizaje; el espaciado baja el recuerdo inmediato pero mejora el aprendizaje medido con retraso.
- Dunlosky et al. (2013): práctica con tests y práctica espaciada son las dos técnicas con mayor utilidad; releer y subrayar, las de menor.
- FSRS (el algoritmo moderno de Anki) es superior a largo plazo, pero necesita del orden de mil repasos por usuario para ajustarse. Con decenas de objetivos no compensa.

**En el harness:** sistema de cajas tipo Leitner por objetivo. Intervalos: caja 1 → 2 días, caja 2 → 7, caja 3 → 21, caja 4 → 60. Aprobar sube una caja; fallar regresa a la caja 1. Aprobar en caja 4 marca el objetivo como `dominado`. El evaluador nunca evalúa el mismo día de la lección.

### 3.6 Evaluador independiente

- Anthropic, *Harness design for long-running application development* (2026): los agentes tienden a elogiar su propio trabajo; es más fácil afinar un evaluador separado para que sea escéptico que volver autocrítico al generador. Ayudaron: criterios con umbral mínimo, ejemplos calibrados con desglose de puntaje y herramientas para revisar el estado real. https://www.anthropic.com/engineering/harness-design-long-running-apps
- Sesgo de autopreferencia en jueces LLM: favorecen sus propios textos o los de su familia de modelos; una evaluación estructurada en varias dimensiones lo reduce (Yang et al., 2026, arXiv:2604.22891).

**En el harness:** el evaluador corre en otro contexto, no ve la conversación del profesor, usa la rúbrica SOLO con ejemplos calibrados (`.claude/skills/escenario/rubrica-solo.md`) y, cuando hay laboratorio, el resultado de `check.sh` pesa más que lo que el alumno diga. Usa el mismo modelo que el profesor: cambiar a uno menor de la misma familia reduce poco el sesgo y arriesga no detectar errores técnicos sutiles.

### 3.7 Contrato de lección

- Anthropic (mismo artículo): antes de cada bloque, generador y evaluador acordaban qué se construiría y cómo se verificaría. Eso conectaba la especificación de alto nivel con criterios comprobables.

**En el harness:** el profesor escribe el contrato antes de enseñar. El evaluador contrasta contra él: "dijo que enseñó X, con evidencia Y; ¿el alumno produce Y en una situación nueva?".

### 3.8 Estado fuera de la conversación

- Anthropic, *Effective harnesses for long-running agents* (2025): cada sesión empieza sin memoria; la solución fue un archivo de progreso más el historial de git, leídos al iniciar. La lista de tareas va en JSON y el agente solo puede cambiar el campo de estado, para que no reescriba el alcance. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents

**En el harness:** `sondeo/<tema>/sondeo.md` (legible) y `estado.json` (estructurado, con permisos por campo según el rol). La búsqueda es por palabras con grep; no se usa búsqueda semántica (Smart Connections) mientras el vault sea de este tamaño y esté organizado por MOC.

### 3.9 El alumno escribe la nota

- Efecto de generación: Bertsch et al. (2007), metaanálisis de 86 estudios, d ≈ 0.40 a favor de generar frente a leer. Schindler y Richter (2023), con textos completos, g = 0.41.

**En el harness:** el profesor crea el esqueleto con encabezados en forma de pregunta; el alumno lo llena; `verificar-nota` corrige después.

### 3.10 Adaptación a TDAH

- Retrieval practice beneficia a estudiantes con TDAH, pero no compensa una codificación pobre; además usan menos estrategias profundas al estudiar (Frontiers in Psychology, 2023, doi:10.3389/fpsyg.2023.1186566).
- Recomendaciones de instrucción: dividir en bloques con puntos de cierre frecuentes y dar estructura externa visible.

**En el harness:** bloques cortos con cierre explícito, mapa visible de dónde va la lección, y en cada bloque una actividad que obliga a codificar en profundidad: explicarse a sí mismo, preguntarse por qué, conectar con algo que ya domina (Linux, redes, AWS). La plantilla está en `.claude/skills/ensenar-leccion/plantilla-nota.md`.

### 3.11 Laboratorios verificables

- Anthropic (2026): el evaluador fue efectivo cuando probaba la aplicación en ejecución en vez de juzgar código o imágenes.

**En el harness:** cada laboratorio tiene `check.sh` que comprueba el estado real del sistema y sale con código 0 o 1. Formato preferido: romper y arreglar. Por defecto en Arch; AWS solo para lo que no se puede simular, siempre con `teardown.sh` y revisión de créditos antes de empezar.

## 4. Ciclo completo

1. **Sesión de profesor.** Lee `sondeo/`. Si hay evaluaciones vencidas, las anuncia. Sondea, planifica, escribe el contrato en `lecciones/`, enseña caja por caja con escenarios, crea el esqueleto de la nota, escribe el registro, agrega o actualiza objetivos (`ensenado`, `proxima_evaluacion` = hoy + 2 días).
2. **El alumno** llena la nota. Opcional: `verificar-nota`.
3. **Sesión de evaluador** (cuando vence `proxima_evaluacion`). Lee contrato y registro, plantea escenarios nuevos o un laboratorio, califica con SOLO, actualiza cajas y escribe el resultado en `sondeo.md`.
4. **Siguiente sesión de profesor.** Empieza por lo que el evaluador marcó como fallido.

## 5. Cómo mejorar el harness

- Cada skill tiene `evals/` con casos y graders. Cuando un agente se comporte mal, se añade un caso que lo reproduzca antes de cambiar el prompt.
- Revisar las calificaciones del evaluador contra el propio juicio del alumno; si divergen, ajustar los ejemplos calibrados de la rúbrica.
- Si el agente empieza a fallar al encontrar notas relacionadas, reconsiderar búsqueda semántica.
