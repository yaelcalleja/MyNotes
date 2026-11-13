---
tags:
  - process
aliases:
  - Namespaces
creada: 2026-11-09
cerrada:
---
###### 💡 **Idea inicial:** 
Dentro del kernel de [[00 - MOC How Linux Works|linux]] tenemos [[06.1 - Inicio del User Space y Arquitectura de systemd|procesos]] que comparten tanto el cpu como la memoria. Pero si pudiéramos darle a un proceso la sensación de que es un kernel separado de linux... lograríamos crear un contenedor.

## Tablas globales

Como sabemos, dentro de linux existen algunas [[04.2 - Anatomía del Filesystem, Inodes y Hard Links#Los componentes internos de un Filesystem|tablas]] que le indican al sistema operativo qué está montado, procesos corriendo, tablas de ruteo, etc.

