---
id: TASK-009
estado: pendiente
creada: 2026-10-27
cerrada:
tipo: contenido
---

## Objetivo
Llevar `vault-check` a 0 errores.

## Hallazgos (2026-10-27)

### Errores: enlaces (21)
- [ ] **15 imágenes `image N.png` inexistentes** (`image.png` e `image 1` a `image 14`): 13 en el MOC de AWS, 1 en `🛡️ S3 Replication Encryption`, 1 en `👤 IAM - Policy Evaluation Logic`. No están en el disco ni en el historial de Git; probablemente se perdieron en la importación desde Notion. Decidir: recuperarlas o quitar los embeds.
- [ ] MOC AWS, línea 1036: `[[🔩 AWS CloudFormation (El "Terraform" de AWS)]]`. El archivo no lleva comillas; corregir el enlace. Esto también resuelve su aviso de huérfana.
- [ ] `🏗️ YAML.md:11`: enlace vacío `[[|Docker]]`.
- [ ] `CI-CD/04 - 🔐 Candado y llave…:9`: enlace vacío `[[|Ansible]]`.
- [ ] `Linux/06.2` y `Linux/00 - MOC`: `[[06.3 - Estructura de Unit Files y Habilitación de Servicios]]` (nota futura, aún sin escribir).
- [ ] `Linux/05.2`: `[[00 - MOC Arranque de Linux y User Space]]` (MOC que no existe).

### Avisos (6)
- [ ] Huérfana: `🏗️ Solution Architectures (Esquema)/EC2 Instance High Availability.md`. Enlazarla desde el MOC.
- [ ] Sin emoji de carpeta: `ELB & ASG (High Availability).md`, `Amazon Elastic Beanstalk.md`, `Amazon Route 53.md`.
- [ ] Falta un espacio: `🌩️Default VPC y Subnets.md` → `🌩️ Default VPC y Subnets.md`.

## Verificación
