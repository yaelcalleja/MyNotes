###### 💡 **Idea inicial:** 
Ya tenemos las 2 bases necesarias [[01 - Namespaces|Namespaces]] para confundir a un proceso y [[02 - Control groups (cgroups)|cgroups]] para limitar su consumo. Ahora ¿Qué es un contenedor entonces?.

## Userspace vs Kernelspace

- Aquí, igual que en la lección anterior, recomendamos darle una leída a [[01 - The Big Picture (Kernel, CPU, Memoria y Procesos)]], dado que la lógica se extrae de ahí. 

Ya sabemos de dicha lección que todo lo que corre de parte del *userspace* se comunica con el *kernelspace* por medio de *syscalls*.

- De ahí partimos en que cambia y que se queda igual.

## Dos cuerpos un mismo corazón.

En linux, lo que realmente cambia entre sus flavors, es el capo (*userspace*);
- ¿Que librerías usa?
- ¿Que software utiliza y para que?

Pero detrás de ese capo (*userspace*), tenemos un mismo motor:
- Linux (*kernelspace*)


Entonces, en teoría podemos clonar ese capo y seguir trabajando sobre un solo motor sí;
```TEXT
- Logramos confundir a nuestro *userspace* para que tenga la apariencia de un flavor de diferente de linux (mismas librerías, mismo software, etc).
  
- Le damos un namespace de PID -> Se ve a sí mismo y no ve los otros procesos
  
- Le damos un namespace de red -> Su propio "lo" y "eth0"
  
- Le damos un namespace de montaje -> Su / puede ser una carpeta que contenga los archivos del flavor (su apk, su sh, su libc)
  
- Y un cgroup que limite cuanto puede consumir
```

## El **contenedor**

Ahí el proceso se confunde y ve toda su librería lista, ningún otro proceso a su alrededor, red propia y un sistema de montaje único -> Soy un sistema operativo distinto.

>[!WARNING] El motor es el mismo
>Aun siendo un flavor distinto, sus *syscalls* siguen hablando con el kernel del host, todo lo que pueda hacer dicho proceso, puede ejecutarse en el kernel como una syscall normal.

