---
aliases:
  - CI
tags:
  - ci
  - workflow
  - continuos_integration
  - validation
creada: 2026-10-27
cerrada: 2026-11-05
---
##### 💡Idea inicial
Ya tenemos todas las piezas, qué son las [[01 - GitHub Branches and Commits#**Branches **|branches]] y [[01 - GitHub Branches and Commits#**Commits **|commits]], cómo mover nuestros cambios a nuestra branch principal con un [[02 - Merge y pull request#🔄 Merge|merge]] y que para que este sea aprobado usamor el [[02 - Merge y pull request#📨 Pull Request|pull request]], sabemos que ansible nos permite [[03 - Estado deseado y --check|verificar cambios antes de ejecutar]] y que para que pueda llegar a nuestro servidor privado dentro la LAN necesita [[04 - Candado y llave (Public keys and Private keys)|llaves ssh para entrar]]. Aquí aterriza la idea completa de ¿por qué usamos [[05 - Workflow|Github workflows]]? Y para que nos sirven los [[06 - Runner self-hosted|Runner self hosted]] y normales también.


>[!TIP] Continuos integtation
>Esta es la etapa dónde github reacciona a nuestros cambios, al escribir un workflow dónde le pedimo que haga x cosa en x servidor, cuando pase x evento, le damos la capacidad de auditar nuestros cambios con herramientas pre-builted.


## CI (**Continuos Integration**)

Pensamos en CI como un auditor de calidad, su trabajo es leer tu código en búsqueda de errores básicos, de seguridad, de edge cases, etc.

- Funciona sobre los workflows:
```TEXT
La forma en la que trabaja es simple, tu le dices en que escenarios deseas que se realicen las pruebas, con que herramientas debe realizarlas, que cosas adicionales debe saber y dónde puede instalarse para realizar dichas pruebas
```

## El primer **CI**

Para construir el CI tenemos que pensar desde lo más básico que se debe testear (que el archivo compile o que tenga sentido) y de ahí escalas a lo más complejo (seguridad, QA, lógica peligrosa, etc).

De ahí entenderemos las necesidades de cada test:
- Si un test requiere conectarse a una máquina privada por LAN usamos ssh y su paridad de llaves para conectarnos por el self-hosted runner.
- Si otro test requiere realmente que usemos un runner self-hosted o basta con uno efímero de github
- Si el que un test sea necesario para otro test involucrará que uses `needs`

#### El ejemplo aplicado para un **playbook ansible**:

```YAML
name: CI

on:
  pull_request:
    branches: [main]          # cada PR hacia main y cada commit nuevo en él

permissions:
  contents: read              # el token del workflow solo puede leer el repo

jobs:
  lint:                       # paso barato: solo mira el código
    runs-on: ubuntu-latest    # VM de GitHub; no necesita la LAN
    steps:
      - uses: actions/checkout@v5           # trae el commit del PR
      - uses: actions/setup-python@v5       # Python limpio en la VM
        with:
          python-version: "3.12"
      - run: pip install ansible-core ansible-lint
      - run: ansible-playbook site.yml --syntax-check
      - run: ansible-lint site.yml

  simular:                    # paso caro: mira el servidor
    needs: lint               # solo si lint pasa
    runs-on: [self-hosted, lan]   # tu self-hosted runner, dentro de la LAN
    steps:
      - uses: actions/checkout@v5
      - run: ansible-playbook site.yml --check --diff
        
```

>[!NOTE] Incremental
>Como vemos **primero construimos para probar lo básico de nuestro código,** así construimos los pipelines, **de menos complejo a más complejo** según sean las pruebas necesarias.

>[!WARNING] Security
>Como vimos, hay una clave que se llama `permissions`, esto es por seguridad, este workflow es únicamente de comprobación y no de despliegue, para que necesitaría crear algo?


