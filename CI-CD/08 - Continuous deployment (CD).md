---
tags:
  - ci-cd
  - continuous_deployment
  - workflow
  - continuous_delivery
aliases:
  - CD
creada: 2026-11-05
cerrada:
---
##### 💡Idea inicial
Ya tenemos nuestro pipeline de [[07 - Continuous Integration (CI)|CI]] con los checks en verde, ahora estamos seguros de que el [[02 - Merge y pull request#Pull Request|pull request]] está listo para hacer [[02 - Merge y pull request#Merge|merge]] a `main`, esto significará que el puntero de `main` avazará a nuestra [[01 - GitHub Branches and Commits#**Branches **|branch]], eso será nuestro trigger para lo que veremos a continuación. Para terminar el pipeline ahora queremos que nuestros cambios sean ejecutados directamente en el códido principal.

Pero ¿Esto no puede ser automático?

## Continuous Deployment: **CD**

Cuando por medio de un pipeline automatizamos el despliegue de nuestro cambios tras la revisión humana del pull request, esto es **Continuous Deployment**.

- No es nada más que un [[05 - Workflow|Github workflows]] que permite, tras aprobar el merge de tu branch a `main`, que se ejecuten ciertas acciones de despliegue a producción.

>[!TIP] Continuos Deployment vs Continuous Delivery
>- Cuando hablamos de **Continuous Deployment**, la diferencia radica en que en cuanto un merge (o sea un push a la branch que desees que normalmente es `main`) es realizado, este workflow se activa y ejecuta sus instrucciones.
>
>- Por el contrario con **Continuous Delivery** al hacer el merge, no se despliega directamente, se queda esperando a tu aprobación para desplegarse (este "botón de aprobado" se consigue con los enviornments).


## Muchos **deployments** por trigger

Ahora el tema es, si un solo trigger como lo es hacer un merge dispara los deployments ¿Qué pasa cuando se disparan varios a la vez?

- **Spoiler:** Ambos se ejecutan al mismo tiempo y hacemos estragos.

Para resolver este problema, tenemos una herramienta que se llama *"concurrencia"*.

>[!NOTE] Uno o dos pero no más.
>Cuando usamos nuestra llave `concurrency`, lo que estamos haciendo es decirle a el pipeline "ejecuta una tarea a la vez y las demás ponlas en la cola".

#### Runs de un mismo grupo

Pero esto no significa que atiende todos, eso haría que hubiera una serie de cambios innecesarios. Para esto solo mantiene dentro de un mismo grupo el que está ejecutando y uno en la cola.

- **Si se lanza otro mientras se ejecuta el anterior, se cancela el que estaba en la cola y se aplica el más nuevo.
- No se pierde nada, recordemos que al final el commit es una foto con todos los cambios anteriores y al hacer merge usamos los que estaban en `main` + los que tenemos en nuestra branch.

#### Cancel in progress

Esta opción nos permite decirle al pipeline que precisamente no debe cancelar lo que estaba haciendo cuando entre una nueva tarea.

## El despliegue **rompio** producción

Aquí está lo más importante, podemos hacer **roll back**, dado que `main` fue el que cambió, si hacemos:

```Bash
git revert <commit>
```

`main` se mueve al commit anteiror, dispara el workflow, crea un nuevo commit del rollback y CD despliega esos cambios de regreso.

>[!DANGER] Cambios en estado vs comandos
>Git revierte los cambios que dejamos en estado "[[07 - Continuous Integration (CI)|CI]]" no los que corren un comando, por lo que realizar comandos tiene su riesgos porque no son reversible con un simple **roll back**

## La anatomía del **workflow** de un **CD**

```YAML
name: CD

on:
  push:
    branches: [main]            # fusionar = push a main

permissions:
  contents: read

concurrency:
  group: despliegue-lab         # un despliegue a la vez contra este servidor
  cancel-in-progress: false     # no cortar uno a medias; los demás esperan

jobs:
  validar:                      # repetimos lo barato: main debe estar sano
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ansible-core
      - run: ansible-playbook site.yml --syntax-check

  desplegar:
    needs: validar
    runs-on: [self-hosted, lan]
    steps:
      - uses: actions/checkout@v5
      - run: ansible-playbook site.yml --diff   # ahora sin --check: aplica de verdad
```