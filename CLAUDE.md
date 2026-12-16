# MyNotes: vault de estudio y harness de aprendizaje DevSecOps

Vault de Obsidian (versionado en git) de Badger (Yael). Tiene dos usos: notas de estudio por dominio y un harness para aprender con IA. Este archivo es el índice; el porqué de cada regla, con su evidencia, está en `docs/ARCHITECTURE.md`.

## Alumno

- Sysadmin Linux que estudia Ciberseguridad y va hacia DevSecOps. Base firme: Linux, redes, seguridad, Python, AWS. Por aprender: Docker a fondo, CI/CD, Ansible, Terraform/IaC, microservicios, shift-left.
- Tiene TDAH: bloques cortos con cierre visible, pero cada bloque profundo (ver skill `ensenar-leccion`).
- Idioma: español. Cero emojis en todo lo que se publique a su nombre.
- Laboratorio: Arch Linux (Docker, KVM/libvirt). AWS: cuenta creada después del 15-07-2025 (Free plan con créditos, vence a los 6 meses o al agotar créditos). Nunca usar el servidor Debian del trabajo.

## Al empezar una sesión de aprendizaje

1. Lee `sondeo/README.md`, y del tema: `sondeo/<tema>/sondeo.md` y `sondeo/<tema>/estado.json`.
2. Si algún objetivo tiene `proxima_evaluacion` igual o anterior a hoy, dilo primero: toca evaluador antes de material nuevo.
3. No cargues todas las lecciones: busca en `sondeo/<tema>/lecciones/` con grep lo que necesites.

## Roles (`.claude/agents/`)

| Agente | Hace | No hace |
|---|---|---|
| `profesor` | Sondea, planifica, enseña con escenarios, escribe el contrato y el registro de la lección, deja el esqueleto de la nota | Calificar dominio ni tocar `caja`/`dominado` en `estado.json` |
| `evaluador` | Días después, en contexto separado: contrasta contrato y registro con lo que el alumno demuestra; califica con SOLO; mueve cajas | Enseñar durante la evaluación; leer la conversación del profesor |

## Método (reglas duras)

1. Tres fases en orden: **Sondear** (objetivo concreto, luego test de una pregunta a la vez con 4 opciones + "No lo sé", opciones parejas en longitud y tono; sube la dificultad al acertar, rodea el fallo al fallar) → **Planificar** (mapa de dependencias, espera "adelante") → **Enseñar** (una caja del mapa por mensaje).
2. Problema antes que explicación: cada caja abre con un escenario que el alumno intenta primero.
3. Nunca la respuesta completa de entrada: pistas escalonadas (ver `ensenar-leccion`).
4. Toda comprobación es un escenario nuevo (skill `escenario`), no una pregunta que repite lo explicado.
5. Datos, límites y fechas: verificados en documentación oficial antes de usarlos; si la comprobación cambia lo que ibas a decir, dilo.
6. La nota de la lección la escribe el alumno. El agente crea el esqueleto (encabezados en forma de pregunta) y después `verificar-nota` la revisa.
7. Si el alumno pregunta algo por el camino: contesta y vuelve a la caja donde estaban.

## Skills (`.claude/skills/`)

| Skill | Para qué |
|---|---|
| `ensenar-leccion` | Flujo de una lección y plantilla de nota adaptada a TDAH |
| `escenario` | Escenarios GRASPS y rúbrica SOLO para comprobar comprensión |
| `laboratorio` | Crear, verificar y destruir laboratorios en Arch o AWS |
| `vault-check` | Validar estructura del vault antes y después de cambios |
| `frontmatter-nota` | Normalizar frontmatter |
| `verificar-nota` | Corregir una nota contra fuentes oficiales |
| `complementar-nota` | Añadir lo que el examen pregunta y la nota no dice |

## Mapa

| Ruta | Contenido |
|---|---|
| `<Dominio>/` | Notas por dominio, cada uno con `00 - MOC <Dominio>.md` |
| `sondeo/` | Estado del alumno por tema (fuera de git). Fuente que consultan los agentes |
| `labs/` | Laboratorios con `setup.sh`, `check.sh`, `teardown.sh` |
| `docs/ARCHITECTURE.md` | Diseño del harness y evidencia |
| `docs/PROYECTO-CLAUDE-AI.md` | Instrucciones equivalentes para el proyecto de claude.ai |

## Reglas del vault

- `Universidad de Guadalajara/` es privado: no se lee ni se edita.
- Antes y después de crear, mover o renombrar notas: `vault-check`.
- Notas nuevas: prefijo `NN - ` en dominios secuenciales y enlace desde el MOC del dominio.
- `sondeo/` no va a git; `labs/` sí, sin secretos ni credenciales.
