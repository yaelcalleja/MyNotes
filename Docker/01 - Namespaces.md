---
tags:
  - process
aliases:
  - Namespaces
creada: 2026-11-09
cerrada: 2026-11-13
---
###### 💡 **Idea inicial:** 
Dentro del kernel de [[00 - MOC How Linux Works|linux]] tenemos [[06.1 - Inicio del User Space y Arquitectura de systemd|procesos]] que comparten tanto el cpu como la memoria. Pero si pudiéramos darle a un proceso la sensación de que es un kernel separado de linux... lograríamos crear un contenedor.

## Tablas globales

Como sabemos, dentro de linux existen algunas [[04.2 - Anatomía del Filesystem, Inodes y Hard Links#Los componentes internos de un Filesystem|tablas]] que le indican al sistema operativo qué está montado, procesos corriendo, tablas de ruteo, entre otras referencias.

>[!TIP] Uso de referencias para el kernel
>Justo es ahí dónde se pone interesante, dado que el kernel obedece a lo que le dicen dichas tablas, si creas una copia distinta de la tabla y se la muestras al kernel, lo haces creer que está viendo un sistema operativo completamente diferente.

## El **namespace**

- Eso es exactamente un **namespace**, una copia de una de esas tablas del sistema.
- Cuando le das un proceso al kernel lo puede meter dentro de ese **namespace**.
- Esto ocasiona que todos los procesos hijos vean esa misma copia de la tabla.
- Lo que cambie en esa tabla, no cambia a la original.

>[!WARNING] Mismo kernel distintas tablas
>Este proceso permite aislar los cambios que se generan desde ese **namespace** hacia las tablas del sistema. Pero el proceso sigue corriendo sobre el mismo kernel, por lo que los permisos de dicho procesos afectarán directamente al kernel del host.


