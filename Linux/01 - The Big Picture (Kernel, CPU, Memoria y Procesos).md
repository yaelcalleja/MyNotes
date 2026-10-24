---
tags:
  - linux
  - kernel
  - arquitectura
  - procesos
aliases:
  - Capas de Linux
  - Context Switch y System Calls
---

# 01 - The Big Picture (Kernel, CPU, Memoria y Procesos)

← Parte de [[00 - MOC How Linux Works]] | Siguiente: [[Linux/02 - Jerarquía de Directorios en Linux (FHS)]] →

## Las 3 capas de abstracción en Linux

El funcionamiento de un sistema Linux se divide en tres niveles principales para administrar recursos y garantizar la estabilidad:

1. **Hardware:** Los componentes físicos reales (CPU, memoria RAM, discos, interfaces de red).
2. **Kernel (Espacio del Kernel / Kernel Space):** Es el núcleo del sistema operativo. Administra el hardware y decide qué proceso usa la CPU y cuándo. El código que se ejecuta a nivel de kernel tiene **acceso ilimitado** al procesador y a toda la memoria RAM.
3. **Procesos de Usuario (User Space):** Son los programas que ejecutamos (navegadores, servidores, la terminal). Tienen un **acceso restringido** a la CPU y a una porción aislada de memoria; así, si un programa de usuario falla o colapsa, no destruye al kernel ni al resto del sistema.

---

## Gestión de CPU: Time Slices y Context Switch

Linux es un sistema **multitarea**, lo que significa que muchos procesos parecen ejecutarse al mismo tiempo en los núcleos (*cores*) del CPU:

- **Time Slice (Rodaja de tiempo):** Es el pequeño intervalo de tiempo (de apenas milisegundos) que el kernel le asigna a un proceso para usar un núcleo del CPU.
- **Context Switch (Cambio de contexto):** Cuando el *time slice* de un proceso se agota (o el proceso queda esperando E/S), el kernel interviene, **pausa el proceso actual, guarda su estado y le cede el CPU a otro proceso**. Todo esto ocurre tan rápido que para el usuario parece simultáneo.

---

## Gestión de Memoria: MMU y Memoria Virtual

Los procesos de usuario nunca interactúan directamente con las direcciones físicas reales de la memoria RAM. En su lugar:

1. Los procesadores modernos incluyen un componente de hardware llamado **MMU (*Memory Management Unit*)**.
2. En conjunto con el kernel, la MMU crea una **Memoria Virtual** para cada proceso, haciéndole creer que tiene un espacio de memoria continuo y exclusivo para él.
3. Por debajo, la MMU traduce y mapea esas direcciones virtuales hacia las ubicaciones físicas reales en la RAM mediante tablas de páginas (*page tables*).

---

## System Calls y Creación de Procesos (`fork` y `exec`)

### ¿Qué es una System Call (Llamada al sistema)?
Dado que un proceso en *User Space* tiene permisos limitados, no puede hacer ciertas acciones por sí solo (como abrir un archivo en el disco o crear otro proceso).
Una **System Call** es la petición formal mediante la cual un proceso de usuario le pide al **Kernel** que ejecute una operación privilegiada en su nombre y le devuelva el resultado.

### ¿Cómo nacen los procesos en Linux? (`fork()` + `exec()`)
En Linux, un proceso no se crea de la nada; **un proceso existente debe clonarse a sí mismo** usando dos llamadas al sistema fundamentales:

1. **`fork()` (Clonación):** El proceso actual (Proceso Padre, por ejemplo tu shell `bash`) hace una llamada `fork()`. El kernel crea un nuevo proceso (**Proceso Hijo**) que es una **copia casi idéntica** del padre en memoria, pero con su propio `PID`.
2. **`exec()` (Reemplazo y ejecución):** Inmediatamente después, el Proceso Hijo llama a la familia de funciones `exec()`. Esto **reemplaza el programa en la memoria del hijo** por el nuevo binario que realmente querías correr (por ejemplo, `ls`), manteniendo su mismo `PID`.

```text
Proceso Padre (ej. bash)
   │
   ├── 1. Llama a fork() ──► Nace Proceso Hijo (clon de bash, nuevo PID)
   │                              │
   │   (El padre espera           ├── 2. Hijo llama a exec("ls")
   │    con wait() sin morir)     │      (Su memoria se transforma en "ls")
   │                              │
   │                              ├── 3. Ejecuta la tarea de "ls"
   │                              │
   ◄──────────────────────────────┴── 4. Retorna resultado y termina con exit()