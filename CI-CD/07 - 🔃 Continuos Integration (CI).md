---
aliases:
  - CI
tags:
  - ci
  - workflow
  - continuos_integration
  - validation
creada: 2026-10-27
---
##### 💡Idea inicial
Ya tenemos todas las piezas, qué son las [[01 - 🪾 GitHub Branches and Commits#**Branches **|branches]] y [[01 - 🪾 GitHub Branches and Commits#**Commits **|commits]], cómo mover nuestros cambios a nuestra branch principal con un [[02 - 🫱🏼‍🫲🏿 Merge y pull request#🔄 Merge|merge]] y que para que este sea aprobado usamor el [[02 - 🫱🏼‍🫲🏿 Merge y pull request#📨 Pull Request|pull request]], sabemos que ansible nos permite [[03 - ☑️ Estado deseado y --check|verificar cambios antes de ejecutar]] y que para que pueda llegar a nuestro servidor privado dentro la LAN necesita [[04 - 🔐 Candado y llave (Public keys and Private keys)|llaves ssh para entrar]]. Aquí aterriza la idea completa de ¿por qué usamos [[05 - 🔁 Workflow|Github workflows]]? Y para que nos sirven los [[06 - 🏰 Runner self-hosted|Runner self hosted]] y normales también.


>[!TIP] Continuos integtation
>Esta es la etapa dónde github reacciona a nuestros cambios, al escribir un workflow dónde le pedimo que haga x cosa en x servidor, cuando pase x evento, le damos la capacidad de auditar nuestros cambios con herramientas pre-builted.


## CI

Pensamos en CI como un auditor de calidad, su trabajo es leer tu código en búsqueda de errores básicos, de seguridad, de edge cases, etc.

- Funciona sobre los workflows:
```TEXT
La forma en la que trabaja es simple, tu le dices en que escenarios deseas que se realicen las pruebas, con que herramientas debe realizarlas, que cosas adicionales debe saber y dónde puede instalarse para realizar dichas pruebas
```

## El primer **CI**

Para construir el CI tenemos que pensar desde lo más básico que se debe testear (que el archivo compile o que tenga sentido) y de ahí escalas a lo más complejo (seguridad, QA, lógica peligrosa, etc).

De ahí entenderemos las necesidades de cada test:
- Si un test requiere conectarse a una máquina privada por LAN usamos ssh y su paridad de llaves
- Si otro test requiere realmente que usemos un runner self-hosted o basta con uno efímero de github
- Si el que un test sea necesario para otro test involucrará que uses `needs`




