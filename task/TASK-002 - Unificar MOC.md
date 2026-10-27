---
id: TASK-002
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: convención
---

## Objetivo
Que todos los dominios usen la misma convención de índice: `00 - MOC <Dominio>.md` dentro de la carpeta del dominio.

## Cambios
- `AWS…/AWS Certified Solutions Architect Associate.md` → `AWS…/00 - MOC AWS Certified Solutions Architect Associate.md`
- `CI-CD/00 - 1️⃣ MOC CI-CD.md` → `CI-CD/00 - MOC CI-CD.md`
- `Linux/00 - MOC How Linux Works.md`: ya cumplía, sin cambios.
- Enlace actualizado en `🏗️ YAML.md`: `[[00 - 1️⃣ MOC CI-CD|CI/CD]]` → `[[00 - MOC CI-CD|CI/CD]]`.

## Verificación
- No había enlaces a la nota índice de AWS.
- `grep -r "1️⃣ MOC"`: sin coincidencias tras el cambio.

## Fuera de alcance
- `Universidad de Guadalajara/` (privado) mantiene sus notas homónimas de carpeta.
