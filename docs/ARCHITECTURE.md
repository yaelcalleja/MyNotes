# ARCHITECTURE.md

Mapa estructural del vault de Obsidian **Dev-Sec-Ops**. Describe *cómo está organizado* el repositorio, no el contenido de las notas.

> Generado a partir de la estructura de archivos (sin leer las notas). Última revisión: 2026-10-27.

---

## 1. Visión general

| Aspecto | Valor |
|---|---|
| Tipo | Vault de Obsidian versionado con Git |
| Notas (`.md`) | ~198 |
| Imágenes (`.png`) | 21 (todas en un único folder `Images/`) |
| Remoto | `git.badger-lab.com/Badger_Otter/DevSecOps-notes` (Gitea/Forgejo auto-hospedado) |
| Sincronización | Plugin `obsidian-git` (commits automáticos `vault backup: <fecha>`) + Obsidian Sync activado |
| Idioma | Español, con términos técnicos en inglés |

```
Dev-Sec-Ops/                         (raíz del vault)
├── AGENTS.md                        instrucciones para agentes de IA
├── docs/                            documentación del harness (este archivo)
├── task/                            control de cambios (una nota por tarea)
├── templates/                       plantillas de Obsidian (nota, MOC, tarea)
├── .claude/skills/                  skills para agentes (Claude Code las carga solo)
├── 💻 AWS CLI Troubleshooting.md    ┐
├── 🐍 Python Troubleshooting.md     ├ notas sueltas en raíz (referencia rápida)
├── 🏗️ YAML.md                       ┘
├── AWS Certified Solutions Architect Associate/   (~165 notas, 21 subtemas, con MOC)
├── CI-CD/                           (6 notas, numeradas, con MOC)
├── Linux/                           (11 notas, numeradas, con MOC)
├── Universidad de Guadalajara/      (privado, ignorado por git)
├── .obsidian/                       configuración del vault
└── .smart-env/                      índice de embeddings (ignorado por git)
```

---

## 2. Dominios de conocimiento

### 2.1 `AWS Certified Solutions Architect Associate/` — dominio principal

Material de estudio para la certificación SAA. Es el ~83 % del vault.

- **Nota índice:** `00 - MOC AWS Certified Solutions Architect Associate.md`.
- **Nota transversal en raíz del dominio:** `Caching Patterns (Estrategias).md`.
- **Subcarpetas por servicio/tema**, cada una con un emoji prefijo que **también se repite en el nombre de sus notas** (p. ej. `🌩️ VPC/🌩️ Internet Gateway (IGW).md`).

| Subcarpeta | Notas |
|---|---|
| 🌩️ VPC | 19 |
| 🛡️ Security & encryption | 15 |
| 🔩 Other Services | 12 |
| 🖧 EC2 | 11 |
| 🤖 Machine Learning | 10 |
| 🏗️ Solution Architectures (Esquema) | 10 (+ `Images/` con 21 png) |
| 🔑 S3 Security | 9 |
| 🧊 Containers | 8 |
| 📉 Data & Analytics | 8 |
| 🚨 Disaster recovery | 8 |
| 👀 Monitoring & audit | 8 |
| 👤 IAM - Advanced | 7 |
| ⚡ Serverless Overviews | 7 |
| 🌎 CloudFront & Global Accelerator | 5 |
| 🗃️ Databases | 5 |
| ⛓️‍💥 Decoupling applications | 5 |
| 🌐 S3 - Advanced | 5 |
| 💿 Storage Extras | 5 |
| 🪣 S3 | 3 |
| 🧭 Route 53 & Elastic Beanstalk | 2 |
| ⚖️ High Availability & Scalability | 1 |

**Convención:** organización por *tema*; solo el MOC lleva numeración (`00`). El orden lo da el MOC.

### 2.2 `CI-CD/` y `Linux/` — cursos secuenciales

Organización por *lección*, con prefijo numérico que fija el orden de lectura:

- `00 - … MOC ….md` → índice del curso (Map of Content).
- `01 -`, `02 -`, … → lecciones en orden.
- Sub-lecciones con decimal: `04.1`, `04.2`, `05.1`–`05.3` (Linux).
- `Linux/` sigue la estructura del libro *How Linux Works*.

### 2.3 Notas sueltas en la raíz

Troubleshooting y referencias rápidas (AWS CLI, Python, YAML). Usan emoji como prefijo pero no pertenecen a ningún dominio.

### 2.4 `Universidad de Guadalajara/` — privado

Apuntes académicos (`SEM4/` con 4 materias). **Excluido de Git** vía `.gitignore`: existe solo en local / Obsidian Sync. Patrón de "folder note": cada materia tiene una carpeta y un `.md` homónimo al mismo nivel (p. ej. `Seguridad de aplicaciones web y móviles/` + `Seguridad de aplicaciones web y móviles.md`).

---

## 3. Convenciones de nombrado

| Convención | Dónde | Ejemplo |
|---|---|---|
| Emoji temático como prefijo | AWS, raíz, CI-CD | `🪣 S3/…`, `🐍 Python Troubleshooting.md` |
| Prefijo numérico `NN -` | CI-CD, Linux | `05 - 🔁 Workflow.md` |
| Sub-numeración `NN.N -` | Linux | `05.2 - El Boot Loader y GRUB.md` |
| `00 - MOC <Dominio>.md` como índice | AWS, CI-CD, Linux | `00 - MOC How Linux Works.md` |
| Nota homónima a la carpeta | UdeG (privado) | `Seguridad de aplicaciones web y móviles.md` |
| Alias entre paréntesis | Todos | `AWS CloudFormation (El Terraform de AWS)` |
| Tags en lista, minúsculas y kebab-case, con el dominio primero | Frontmatter | `tags: [linux, systemd]`; los MOC añaden `moc` |

### Formato base del frontmatter

Todas las notas de los dominios y de la raíz siguen este encabezado. Lo aplica la skill `frontmatter-nota`; las plantillas ya lo traen.

| Propiedad | Valores | Regla |
|---|---|---|
| `tags` | lista | 1.º dominio (`aws`, `ci-cd`, `linux`), luego 1-4 de tema; minúsculas kebab-case; los MOC añaden `moc` |
| `aliases` | lista | Puede ir vacía (`[]`) |
| `tipo` | `moc` · `leccion` · `referencia` · `nota` | Según el nombre o la ubicación de la nota |
| `estado` | `borrador` · `en-revision` · `completa` | `completa` solo la marca el usuario |
| `creada` | `AAAA-MM-DD` | Fecha del primer commit en Git |

Otras propiedades (`notion-id`…) se conservan al final. Las notas de Excalidraw quedan fuera.

**Inconsistencias detectadas** (candidatas a normalizar):
- Emojis en nombres de carpeta y archivo complican rutas en terminal/scripts (incluye secuencias ZWJ como `⛓️‍💥`).
- Imágenes concentradas en una sola subcarpeta; no hay carpeta global de adjuntos.
- Excepción a la regla del emoji: en `🏗️ Solution Architectures (Esquema)` cada patrón lleva su propio emoji.
- Estado de la validación: `vault-check` en 0 errores y 0 avisos desde TASK-009 (2026-10-27).

---

## 4. Capa de herramientas (`.obsidian/`)

**Core plugins relevantes activos:** graph, backlink, outgoing-link, tag-pane, properties, canvas, bases, templates, daily-notes, note-composer, outline, bookmarks, sync.

**Community plugins:**

| Plugin | Rol |
|---|---|
| `obsidian-git` | Backups automáticos a Git (`vault backup: …`) |
| `obsidian-excalidraw-plugin` | Diagramas (posibles `.excalidraw.md`) |
| `execute-code` | Ejecutar bloques de código dentro de las notas |
| `obsidian-importer` | Importación desde otras apps |
| `obsidian-style-settings` | Ajustes del tema |

**Tema:** Kanagawa Palette. **Ajustes clave:** `alwaysUpdateLinks: true` (renombrar notas actualiza enlaces automáticamente) y `userIgnoreFilters: [templates/]`.

**Templates:** carpeta `templates/`, formato de fecha `YYYY-MM-DD` (`.obsidian/templates.json`).

**`.smart-env/`:** índice de embeddings de *Smart Connections* (búsqueda semántica). El plugin ya no aparece en `community-plugins.json`, así que es probablemente un residuo. Ignorado por Git.

---

## 5. Control de versiones

- Rama única `main`, commits automáticos de `obsidian-git` más ediciones ocasionales desde la web del remoto.
- `.gitignore` excluye: `Universidad de Guadalajara/`, estado de workspace de Obsidian, `.trash/`, `.smart-env`, basura de SO.
- `.obsidian/` (salvo workspace) **sí** se versiona → la configuración del vault es reproducible.

---

## 6. Harness para agentes

| Archivo | Propósito |
|---|---|
| `AGENTS.md` | Reglas de trabajo para agentes de IA |
| `docs/ARCHITECTURE.md` | Este mapa estructural |
| `task/` | Control de cambios: `README.md` (formato + índice), `TASK-NNN - <título>.md` y `Tareas.base` (vista dinámica) |
| `templates/` | Plantillas: `Plantilla - Nota`, `Plantilla - MOC`, `Plantilla - Tarea` |
| `.claude/skills/` | Skills de agentes: `<nombre>/SKILL.md` (índice en su `README.md`) |
| `.claude/skills/vault-check/` | Validador estructural: enlaces, MOC, huérfanas, nombres y tags |
| `.claude/skills/frontmatter-nota/` | Normaliza el frontmatter al formato base (diff → aprobación → `--apply`) |
| `docs/REPORTE-*.md` | Reportes técnicos de agentes: solo locales, ignorados por Git |
| `.claude/settings.json` | Permisos: allow `ls`/`find`/`grep`/`git status\|log\|diff`/vault-check; deny `Read`/`Edit` en `Universidad de Guadalajara/` y `.smart-env/` |

**Reglas operativas para agentes:**
1. No leer notas completas salvo que la tarea lo exija; usar `find`/`ls` para estructura.
2. Ignorar `.git/`, `.smart-env/` y `.obsidian/plugins/` al explorar.
3. No tocar `Universidad de Guadalajara/` sin indicación explícita (privado).
4. Al renombrar o mover notas, hacerlo desde Obsidian o actualizar los `[[wikilinks]]` manualmente: fuera de Obsidian `alwaysUpdateLinks` no aplica.
5. Respetar las convenciones de la sección 3 al crear notas nuevas.
6. Todo cambio estructural se registra como tarea en `task/` y se añade a su índice.
