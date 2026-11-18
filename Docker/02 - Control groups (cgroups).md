---
tags:
  - process
  - control_groups
  - resources
  - cgroups
aliases:
  - cgroups
creada: 2026-11-13
---
###### 💡 **Idea inicial:** 
Ya podemos asilar los procesos por medio de los [[01 - Namespaces|Namespaces]], ahora necesitamos controlar los recursos que dicho proceso puede consumir, dado que comparten el mismo kernel, esto es igual a compartir los recursos del sistema. Sí uno de ellos crece mucho, activamos el [[04.1 - Discos, Particiones y Sistemas de Archivos Virtuales#Memoria Swap y el OOM Killer|oom killer]] y nos quedamos sin procesos base.

## El cielo es el límite

>[!TIP]
>Para esta lectura si que es aconsejable darle una leída a la lección de [[06.4 - Control Groups (cgroups), Tipos de Servicio y Socket Activation#Jobs y el rastreo de procesos con `cgroups`|Control Groups y systemd]] que nos ofrece **how linux works**.

- Para realizar un correcto aislamiento de un proceso, usamos los [[06.4 - Control Groups (cgroups), Tipos de Servicio y Socket Activation#Jobs y el rastreo de procesos con `cgroups`|cgroups]].
- En la nota citada dentro del texto hablamos que son, pero aquí hacemos un paréntesis.

Al tener un sistema de rastreo de nuestros procesos, además de una limitación de recursos por medio del [[06.1 - Inicio del User Space y Arquitectura de systemd|Init]], podemos crear un proceso que limita la cantidad de recursos que consume incluyendo a todos sus procesos hijos "*fork()*".

## El registro

Ahora, estos cgroups no son nada más que unos archivos en `/sys/fs/cgroups`.

- Ahí encontraras subcarpetas que se relacionan a un grupo.
- Sus archivos son contadores y límites (ej; `memory.max=3000M`).
- **Todo hijo que nazca de un proceso padre, hereda su grupo**.

>[!WARNING] El uso de recursos es para todos
>Cuando decimos que init (systemd actualmente) puede rastrear los procesos, **es literal**, incluso si dicho proceso hijo hace *fork()* n cantidad de veces, ese proceso hijo sigue en el mismo cgroup, así que si se excede el recurso, OOM killer matará a un proceso para respetar el límite.
>
>**Nota mental:** El límite del recurso se aplica a todo el **cgroup**.

## Los **"contenedores"**

Atando ambas ideas, *namespaces* y *cgroups*, tenemos una forma óptima de crear un proceso aislado que consuma x cantidad de recursos.


```TEXT
Ahí cobra sentido el uso de cgroups para contenedores.
Tu solo te preoucupas de limitar recursos y de confundir al sistema con las copias de las tablas.
Cgroups límita la escalabilidad de dicho proceso.
```

