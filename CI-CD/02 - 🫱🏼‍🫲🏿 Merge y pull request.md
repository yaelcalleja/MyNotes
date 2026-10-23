Dónde convergen las ramas y los commits para el trabajo colaborativo.

#### 💡Idea inicial

Cómo vimos en [[01 - 🪾 GitHub Branches and Commits|la nota anterior]], nuestros commits tienen [[01 - 🪾 GitHub Branches and Commits#**Commits **|3 datos]]
1. Autor, fecha y mensaje
2. Commit padre
3. Instantánea de los archivos 

Y las branches [[01 - 🪾 GitHub Branches and Commits#**Branches **| nos permitían apuntar al commit más actual]] y crear una nueva etiqueta aparte para crear commits sobre esa etiqueta sin afectar a la branch principal `main`.
Ahora ¿**cómo se puede mover mi etiqueta con nuevos cambios a la etiqueta principal?**
## 🔄 Merge

	Los unificamos con un merge

Para este movimiento tenemos dos casos
### Fast-Forward

Para este movimiento, el puntero de `main`no ha recibido ninguna actualización de otras ramas y solo quieres que se añadan los cambios de tu rama actual.

- En ese caso el puntero de *main* se mueve a la ubicación de la rama que fusionas y no crea un nuevo commit.

C1 ← C2 ← C3 ← C4 ← C5
                    ↑
               main, feature

### Commit M

En el segundo escenario mientras en tu rama hacías los cambios, dentro de `main`se hicieron cambios y el puntero avanzó.

- En ese caso para poder mergear sin perder los cambios de los commits que se hicieron en `main`, se tiene que realizar un commit nuevo "M" en dónde tiene dos padres, tu commit y el nuevo puntero actual de tu `main`y que contiene una instantánea que combina ambos trabajos. 
- Una vez tenemos este nuevo commit, `main` mueve su puntero a M.

C1 ← C2 ← C3 ← C6 ←──     M
            ↖            ↙       ↑
             C4 ← C5       main

## 📨 Pull Request

Finalmente, como no quieres que estos cambios se vean reflejados sin probar que si funcionan en tu rama principal, los pull request crean un mensaje y petición con los cambios que se van a incorporar a tu rama principal, para que tu los apruebes.

-  Aunque  se menciona que el pull request es una solicitud para enviar los cambios hechos, en realidad lo que pedimos es mover el puntero de la rama actual al commit.
- Por eso, aunque sea una petición que se hace en un tiempo, si tu añades más commit mientras el PR está vigente, esos cambios que hiciste tras hacer la petición también se ven  incluidos (Por que solo se mueven los punteros, no le importa tus cambios).
- El PR compara las dos etiquetas tal como están _en este momento_. Si `main` se mueve, la comparación se actualiza sola, y si los cambios chocan, GitHub te avisará de un conflicto.