---
tags:
  - ci-cd
  - workflow
  - pipeline
aliases:
  - Github workflows
creada: 2026-10-27
---

###### 💡 **Idea inicial:** 
Como se mencionaba anteriormente, cuando haces un [[02 - 🫱🏼‍🫲🏿 Merge y pull request#📨 Pull Request|pull request]] mueves [[01 - 🪾 GitHub Branches and Commits#**Branches **|branch/puntero]]  `main` al [[01 - 🪾 GitHub Branches and Commits#**Commits **|commit]] más actual de nuestra branch `feature`. Pero ahora falta describir que debe pasar cuando se haga este movimiento.

## ⬇️ El instructivo (Workflows)

Github ya está preparado para recibir tus instrucciones, para poder comenzar a ejecutarlo basta con tener tu carpeta `.github/workflows` dentro del repositorio.

#### Las 4 grandes preguntas:

Ahora necesitas decirle que debe hacer cuando existan cambios en el repo, para ello tenemos nuestro formato [[🏗️ YAML|YAML Language]] para indicar en una serie de clave -> valor, qué deseas que haga.

>[!TIP] Hablar con sistemas deterministas
>Para indicarle a un sistema qué debe de hacer frente a que cosa, necesitas responder a las preguntas:
> - **¿Cuándo?** --> Que lo va a disparar.
> - **¿Dónde?** --> Su lugar de arranque:[[06 - 🏰 Runner self-hosted|Runner]].
> - **¿Qué?** --> Que debe ejecutar.
> - **¿Orden?** --> En que orden van los bloques de trabajo

Entonces cada clave del documento del workflow responde a dichas preguntas.

## El **workflow** resolviendo esas preguntas

```YAML
name: CI                         # un nombre para verlo en GitHub

on:                              # ① CUÁNDO
  pull_request:                  #    al abrir un PR o subir commits a él…
    branches: [main]             #    …si el PR apunta a main
  push:                          #    y cuando llegan commits nuevos…
    branches: [main]             #    …a main (por ejemplo, al fusionar)

jobs:                            # bloques de trabajo
  validar:                       # un job llamado «validar»
    runs-on: ubuntu-latest       # ② DÓNDE
    steps:                       # ③ QUÉ: lista de pasos, en orden
      - uses: actions/checkout@v4          # paso 1: descarga el repo en la máquina
      - run: pip install ansible-lint      # paso 2: una orden de shell
      - run: ansible-lint site.yml         # paso 3: otra orden

  otro_job:
    needs: validar               # ④ ORDEN: solo si «validar» termina bien
    runs-on: ubuntu-latest
    steps:
      - run: echo "validar ha pasado"
```