---
tags:
  - private_network
  - self-hosted
  - runner
aliases:
  - Runner
creada: 2026-10-27
---
##### 💡Idea inicial
Estamos respondiendo a la pregunta [[05 - 🔁 Workflow#Las 4 grandes preguntas|¿Dónde?]]. Para que nuestra [[01 - 🪾 GitHub Branches and Commits#**Branches **|Branch]] `feature` se mueva hacia nuestro `main`, realizamos un [[02 - 🫱🏼‍🫲🏿 Merge y pull request#📨 Pull Request|pull request]], ahí entra nuestro [[05 - 🔁 Workflow|Github workflows]], intenta ejecutar las pruebas, pero... ¿en dónde va a ejecutarlas?

## El espacio (**Runner**)

Para poder descargar las herramientas y ejecutar las pruebas, necesitamos un espacio donde puedan vivir. Eso es un **runner**

>[!TIP] Runner
>Es una VM que realiza tus indicaciones dentro del [[🏗️ YAML|YAML Language]], descarga las herramientas y las ejecuta.

>[!WARNING] Github runner
>Cuando usamos los runners que están especificados para correrse desde github, estamos usando una VM de su propia infraestructura, por lo que nos atenemos a que usen una cantidad limitada de recursos antes de cobrarte por uso.

## Self-hosted

El concepto es usar un proceso que está corriendo dentro de [[06.1 - Inicio del User Space y Arquitectura de systemd|systemd]] y mantiene una conexión HTTPS abierta hacia github, esto para vigilar si algo cambia. En caso de cambiar, recibe la petición, corre tus pruebas dentro de sí y se conecta para hacer el despliegue.

- Dicho **runner** vive dentro de tu host, así no usas infraestructura de alguien más y puedes usarlo "gratis".

>[!WARNING] Uso gratuito
>A la fecha de hacer este recurso se mantiene en el mismo estado "gratuito", pero hay rumores que empiecen a cobrar por `self-hosted runners`

#### Las etiquetas (**tags**)

- Aquí conviene hacer énfasis en el cómo github identifica que es una instancia self-hosted dentro del [[🏗️ YAML|YAML Language]].
 
 1. Al registrar el runner recibe unas etiquetas `self-hosted`, `linux` y `64`
	1.1 Puedes añadir tus propias etiquetas, por ejemplo: `lan`

2. En el workflow basta con usar las etiquetas en: ```
```YAML
runs-on: [self-hosted, lan] # Aquí usamos las etiquetas y GH hace todo
```

3. Github entiende que estamos hablando de una máquina `self-hosted` y que es la que tiene la etiqueta `lan`.

4. Añade los trabajos a una queue que tu servicio de [[06.1 - Inicio del User Space y Arquitectura de systemd|systemd]] se mantiene escuchando (hay tiempo límite para la espera de este trabajo o `job`. 

5. Cuando capta que es una señal para el, lo ejecuta.

>[!TIP] La pregunta
>En realidad, este sistema de systemd crea un tráfico de salida para preguntar que `jobs` están disponibles, por eso es que funciona muy bien con la seguridad, es tráfico saliente y github nunca entra solo deja el mensaje en la puerta, tu sales y lo recojes.

#### Uso de **recursos locales** y **seguridad**

Es justo ahí, que esta opción toma peso, al ser una máquina personal la que corre el **runner**, el usuario encargado de realizar dicho workflow recibe permisos para ejecutar en tu máquina local.


>[!DANGER] Escalada de privilegios
>Es importante crear un usuario con permisos granulados, **los permisos de los usuarios pueden ejecutar en la máquina lo que sea necesario en su workflow**


- Si corregimos esta vulnerabilidad tenemos la ventaja de poder usar los recursos dentro de la máquina que hace de runner.
- Por ejemplo podemos usar las [[04 - 🔐 Candado y llave (Public keys and Private keys)|keys de ssh]] para conectarte a una máquina LAN sin internet directo.
- Así podemos usar CI/CD sin necesidad de darle internet a nuestro servidor directamente.