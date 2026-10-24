---
tags:
  - linux
  - filesystem
  - fhs
  - directorios
aliases:
  - Jerarquía de directorios
  - Directorios en Linux
---

# 02 - Jerarquía de Directorios en Linux (FHS)

← Anterior: [[01 - The Big Picture (Kernel, CPU, Memoria y Procesos)]] | Siguiente: [[03 - Dispositivos, devtmpfs y udev]] →

> [!note] Referencia cruzada
> Para los comandos básicos de navegación y manipulación del sistema, revisar la nota de **Comandos útiles en Linux**.

En Linux todo parte del directorio raíz **`/`** siguiendo el estándar **FHS (*Filesystem Hierarchy Standard*)**.

## Directorios principales en `/`

| Directorio | Propósito principal |
| :--- | :--- |
| **`/bin`** | Ejecutables esenciales de usuario de uso común (`ls`, `cp`, `cat`, `bash`). |
| **`/sbin`** | Ejecutables esenciales **del sistema** (*System Binaries*), pensados para el administrador/`root` (`fdisk`, `iptables`, `init`). |
| **`/boot`** | Archivos necesarios para el arranque: el cargador GRUB, `initramfs` y el propio **kernel (`vmlinuz`)**. |
| **`/dev`** | Contiene los **Device Files** (archivos especiales que representan dispositivos de hardware o virtuales). |
| **`/etc`** | Archivos de configuración global del sistema (usuarios, redes, servicios, contraseñas). |
| **`/home`** | Directorios personales de los usuarios normales (`/home/usuario`). |
| **`/lib`** | Librerías esenciales (código compartido que usan los binarios de `/bin` y `/sbin`). Existen librerías **estáticas** (`.a`) y **compartidas/dinámicas** (`.so`). |
| **`/media`** | Punto de montaje base automático para medios extraíbles (memorias USB, discos externos). |
| **`/opt`** | Software adicional o paquetes de terceros autocontenidos (no todos los paquetes lo usan). |
| **`/proc`** | Sistema de archivos virtual explorable que expone estadísticas de los **procesos en ejecución** y parámetros internos del kernel en tiempo real. |
| **`/sys`** | Sistema de archivos virtual (`sysfs`) similar a `/proc`, pero estructurado para exponer información y topología de **dispositivos de hardware** y subsistemas del kernel. |
| **`/tmp`** | Directorio para archivos temporales pequeños. Se limpia al reiniciar o tras cierto tiempo. Al ser compartido por todos los procesos, **no debe usarse para guardar archivos importantes**. |
| **`/var`** | Datos variables generados durante la ejecución del sistema (*runtime records*): logs (`/var/log`), colas de correo, bases de datos, cachés. |

---

## El directorio `/usr` (Unix System Resources)

`/usr` contiene una jerarquía interna muy parecida a la de `/`. Históricamente, cuando los discos eran muy pequeños, `/` solo guardaba lo mínimo indispensable para arrancar la máquina y montar luego `/usr` desde otro disco más grande.

> [!tip] Dato moderno (`usrmerge`)
> En la mayoría de distribuciones modernas, `/bin`, `/sbin` y `/lib` en la raíz son en realidad **enlaces simbólicos** que apuntan directamente a `/usr/bin`, `/usr/sbin` y `/usr/lib`.

### Subdirectorios importantes dentro de `/usr`:
- **`/usr/include`**: Archivos de cabecera (*header files* `.h`) utilizados por el compilador de C.
- **`/usr/local`**: Jerarquía reservada para que el administrador compile e instale su propio software localmente sin chocar con los paquetes del sistema.
- **`/usr/share`**: Archivos independientes de la arquitectura que podrían compartirse entre distintos sistemas sin perder funcionalidad (iconos, diccionarios, fuentes).
- **`/usr/share/man`** *(antes `/usr/man`)*: Contiene los manuales del sistema (*man pages*).
- **`/usr/share/info`** *(antes `/usr/info`)*: Contiene los manuales de documentación GNU `info`.