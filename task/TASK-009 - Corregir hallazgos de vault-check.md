---
id: TASK-009
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: contenido
---

## Objetivo
Llevar `vault-check` a 0 errores.

## Hallazgos (2026-10-27)

### Errores: enlaces (21)
- [x] **15 imágenes `image N.png` inexistentes** (`image.png` e `image 1` a `image 14`): 13 en el MOC de AWS, 1 en `🛡️ S3 Replication Encryption`, 1 en `👤 IAM - Policy Evaluation Logic`. No están en el disco ni en el historial de Git; probablemente se perdieron en la importación desde Notion. Decidir: recuperarlas o quitar los embeds.
- [x] MOC AWS, línea 1036: `[[🔩 AWS CloudFormation (El "Terraform" de AWS)]]`. El archivo no lleva comillas; corregir el enlace. Esto también resuelve su aviso de huérfana.
- [x] `🏗️ YAML.md:11`: enlace vacío `[[|Docker]]`.
- [x] `CI-CD/04 - 🔐 Candado y llave…:9`: enlace vacío `[[|Ansible]]`.
- [x] `Linux/06.2` y `Linux/00 - MOC`: `[[06.3 - Estructura de Unit Files y Habilitación de Servicios]]` (nota futura, aún sin escribir).
- [x] `Linux/05.2`: `[[00 - MOC Arranque de Linux y User Space]]` (MOC que no existe).

### Avisos (6)
- [x] Huérfana: `🏗️ Solution Architectures (Esquema)/EC2 Instance High Availability.md`. Enlazarla desde el MOC.
- [x] Sin emoji de carpeta: `ELB & ASG (High Availability).md`, `Amazon Elastic Beanstalk.md`, `Amazon Route 53.md`.
- [x] Falta un espacio: `🌩️Default VPC y Subnets.md` → `🌩️ Default VPC y Subnets.md`.

## Cambios aplicados
- **Embeds:** eliminados los 15 `![[image N.png]]` (decisión del usuario: no se recuperan). Las líneas que solo contenían el embed se borraron.
- **CloudFormation:** enlace sin comillas en el MOC de AWS.
- **Enlaces vacíos:** `[[|Docker]]` → `Docker` y `[[|Ansible]]` → `Ansible` (texto plano: no existen esas notas).
- **Linux 05.2:** `[[00 - MOC Arranque de Linux y User Space]]` → `[[00 - MOC How Linux Works]]`, igual que el resto de lecciones.
- **Linux 06.3:** creado un borrador `06.3 - Estructura de Unit Files y Habilitación de Servicios.md` con la plantilla de nota, porque el MOC ya la lista en el capítulo 6.
- **Huérfana:** `[[EC2 Instance High Availability]]` añadido al final del MOC de AWS.
- **Renombrados (`git mv`) y enlaces del MOC actualizados:**
  - `ELB & ASG (High Availability)` → `⚖️ ELB & ASG (High Availability)`
  - `Amazon Route 53` → `🧭 Amazon Route 53`
  - `Amazon Elastic Beanstalk` → `🧭 Amazon Elastic Beanstalk`
  - `🌩️Default VPC y Subnets` → `🌩️ Default VPC y Subnets`

## Verificación
- `vault-check` antes: 21 errores, 6 avisos. Después: **0 errores, 0 avisos** (exit 0).
- `git diff`: solo cambian las líneas previstas.

