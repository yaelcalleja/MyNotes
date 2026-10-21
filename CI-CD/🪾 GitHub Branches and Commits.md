La funcionalidad de linaje del avatar aplicado a GitHub.

Los commits son los punteros que miran hacia atrás (ancestros) y las branch una etiqueta con nombre que apuntan a la actualidad (El avatar actual).

## **🔑 Conceptos.**

### **Commits:** 

- Son todos los cambios que dejas listo en staging para ser enviados a remoto, este commit es un puntero que apunta hacia el commit anterior, **no es una copia**,es decir, que guarda una instantánea de los archivos como están, el dueño del commit, la fecha, el mensaje y el commit anterior (su *padre*). 
- Así todos los commits son una línea que apunta al anterior y el predecesor apunta al anterior también y así hasta el inicio. 

- **C1 ← C2 ← C3**

- Cada commit se hashea apartir de su contenido y así detectamos cambios y más importante, su identificador. Pero esto deja un hueco ¿cómo sabe github donde está el commit más actual si solo apunta hacia atrás?

- **a3f9c21**

### **Branches:**

- El concepto de branches lo definimos como una etiqueta nombrada (puntero) ex; 'main', que apunta a el commit más reciente de su linea de commits. 

- C1 ← C2 ← C3
           ↑
          main

- Por eso, cuando creamos una branch nueva, lo que hacemos es tomar esa linea de commits, crear una nueva etiqueta ex; 'feature', y comenzar a crear nuestros commits sobre esa etiqueta. 
- En cada repositorio existe una branch que es la predeterminada (suele ser 'main') de la que parten el resto de ramas.