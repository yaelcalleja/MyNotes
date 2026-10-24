---
tags:
  - linux
  - devices
  - udev
  - devtmpfs
  - hardware
aliases:
  - Archivos de dispositivo
  - Cómo funciona udev
---

# 03 - Dispositivos, devtmpfs y udev

← Anterior: [[02 - Jerarquía de Directorios en Linux (FHS)]] | Siguiente: [[04.1 - Discos, Particiones y Sistemas de Archivos Virtuales]] →

## Todo es un archivo: `/dev` y los tipos de dispositivos

Al igual que en otros sistemas UNIX, Linux presenta los dispositivos de Entrada/Salida (I/O) como archivos especiales llamados **Device Files** (o *device nodes*) dentro del directorio **`/dev`**.

Al ejecutar `ls -l /dev`, la **primera letra** de la columna de permisos nos revela de qué tipo de dispositivo se trata:

|  Letra  | Tipo de Dispositivo                   | Cómo funciona                                                                                                                                                                                                                                                                                      |
| :-----: | :------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`b`** | **Block Device** *(Bloque)*           | Los programas acceden a los datos en bloques de tamaño fijo (*fixed chunks*) con acceso aleatorio. Ejemplo: discos duros, SSDs, particiones (`/dev/sda`).                                                                                                                                          |
| **`c`** | **Character Device** *(Carácter)*     | Interactúan con flujos continuos de datos (*data streams*) carácter por carácter. No tienen un tamaño fijo ni se recorren hacia atrás; al leer o escribir en ellos, el kernel envía los bytes directamente al driver del dispositivo. Ejemplo: terminales (`/dev/tty`), puertos serie, impresoras. |
| **`p`** | **Pipe Device** *(Named Pipe / FIFO)* | Similar a un dispositivo de carácter, pero en el otro extremo del flujo de E/S hay **otro proceso de usuario** en lugar de un driver del kernel.                                                                                                                                                   |
| **`s`** | **Socket Device**                     | Interfaces de propósito especial utilizadas para la comunicación entre procesos (**IPC**, *Inter-Process Communication*) locales o de red.                                                                                                                                                         |

---

## Nombres de dispositivos comunes en `/dev`

- **`/dev/sd*` (SCSI Disk):** Discos de almacenamiento (SATA, USB, SAS). Sus siglas vienen de *SCSI (Small Computer System Interface)*, un estándar clásico que el subsistema moderno del kernel (`libata`) sigue utilizando para nombrar los discos (`/dev/sda`, `/dev/sdb`).
- **`/dev/sr*` (SCSI ROM):** Unidades de discos ópticos (CD/DVD/Blu-ray). Se usan tanto para montar discos en lectura como para enviar comandos de grabación.
- **`/dev/hd*`:** Interfaz obsoleta para discos IDE/PATA antiguos. *(Si hoy ves un disco SATA listado como `/dev/hda`, significa que la BIOS está en modo emulación IDE/Legacy y conviene cambiarlo a modo AHCI/SATA).*
- **`/dev/tty*`, `/dev/pts/*` y `/dev/tty` (Terminales):** Interfaces para mover caracteres entre un proceso de usuario y una sesión de E/S.
  - **Consolas Virtuales (`/dev/tty1`, `/dev/tty2`...):** Sesiones de texto provistas directamente por el kernel. Puedes cambiar entre ellas con `Ctrl + Alt + F1..FN` (o `Alt + F1..FN` si ya estás fuera del entorno gráfico). El servidor gráfico (Xorg/Wayland) suele ocupar una `tty` libre al iniciar.
  - **Pseudoterminales (`/dev/pts/0`, `/dev/pts/1`...):** Terminales virtuales creadas dinámicamente por emuladores de terminal dentro de una interfaz gráfica o sesiones remotas por SSH.
  - **`/dev/tty`:** Apunta siempre a la terminal activa del proceso actual.
- **`/dev/ttyS*`:** Puertos serie RS-232 (*Serial Ports*). Requieren configurar parámetros específicos (baudios, paridad) para comunicarse con hardware externo como switches o routers.
- **`/dev/lp0`, `/dev/lp1`:** Puertos paralelos (*Line Printer*), hoy reemplazados por USB. Permitían enviar datos directo a una impresora (aunque requerían enviar un carácter de *form feed* al final para expulsar la hoja).
- **`/dev/snd/*`, `/dev/dsp`, `/dev/audio`:** Dispositivos de audio manejados por **ALSA** (*Advanced Linux Sound Architecture*, el estándar actual en el kernel) o el antiguo **OSS** (*Open Sound System*).

---

## El problema del orden dinámico y la dupla `devtmpfs` + `udevd`

Los nombres como `/dev/sda` o `/dev/sdb` se asignan conforme el kernel va detectando los puertos al arrancar. Esto hace peligroso usar `/dev/sda` directamente en scripts o configuraciones críticas, porque **el nombre puede cambiar entre reinicios** si conectas otro disco.

Antiguamente, los nodos en `/dev` eran estáticos (creados a mano con `mknod`), o dependían solo del espacio de usuario causando condiciones de carrera (*race conditions*) al arrancar. Hoy esto se resuelve combinando **`devtmpfs`**, **`/sys` (`sysfs`)** y **`udevd`**:

1. **`devtmpfs` (Kernel Space):** Es un sistema de archivos temporal montado en `/dev` desde el arranque temprano. Cuando el kernel detecta un dispositivo físico, `devtmpfs` **crea al instante el nodo en crudo** (ej. `/dev/sda`) con sus números identificadores (*major/minor numbers*) y el kernel emite una señal llamada **`uevent`** hacia el espacio de usuario.
2. **`udevd` (User Space Daemon):** Escucha esos `uevents`. Al recibir uno, lee todas las propiedades físicas del dispositivo (fabricante, número de serie, **UUID**) desde **`/sys`**, aplica reglas de permisos y **crea enlaces simbólicos persistentes** dentro de `/dev` (como `/dev/disk/by-uuid/...` o `/dev/disk/by-id/...`) que apuntan al nodo crudo creado por `devtmpfs`.

---

## Flujos de Eventos de Hardware

### 1. Conexión en caliente (*Hotplug* de un USB)
```text
[Kernel corriendo] 
   ──► Usuario conecta USB 
   ──► Kernel detecta el hardware físico
   ──► devtmpfs crea el nodo en crudo (/dev/sdb)
   ──► Kernel emite uevent al User Space
   ──► udevd recibe el uevent y lee metadatos en /sys
   ──► udevd aplica permisos y crea symlinks persistentes en /dev/disk/...
   ──► El usuario o entorno gráfico ya puede usar el dispositivo
```
### 2. Detección de un SSD durante el arranque (_Boot_)

Plaintext

```
[Kernel arranca] 
   ──► Se monta devtmpfs en /dev
   ──► Kernel detecta el disco SATA/NVMe
   ──► devtmpfs crea el nodo en crudo (/dev/sda)
   ──► Kernel encola/envía uevents
   ──► Inicia el User Space y arranca el demonio udevd
   ──► udevd procesa los uevents leyendo la topología en /sys
   ──► udevd aplica reglas y crea los symlinks en /dev
```