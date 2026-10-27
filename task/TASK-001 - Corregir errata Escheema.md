---
id: TASK-001
estado: hecha
creada: 2026-10-27
cerrada: 2026-10-27
tipo: estructura
---

## Objetivo
Corregir la errata en el nombre de la carpeta de arquitecturas de AWS.

## Cambios
- `AWS Certified Solutions Architect Associate/🏗️ Solution Architectures (Escheema)/` → `…(Esquema)/` (`git mv`, 31 archivos: 10 notas + 21 imágenes).

## Verificación
- `grep -r Escheema` sobre `.md`/`.json`: sin coincidencias, antes ni después. Los enlaces e imágenes usan nombre de archivo, no ruta, así que no se rompe nada.
