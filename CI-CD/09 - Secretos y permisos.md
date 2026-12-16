---
tags:
  - security
  - self-hosted
  - secrets
  - permissions
  - defense-in-depth
  - minimum-privilege
aliases:
  - secrets
creada: 2026-11-18
cerrada: 2026-11-21
---
##### 💡Idea inicial
Como todo en este mundo informático, se necesitan "*hardenear*" los recursos para evitar ataques. Como vimos el [[06 - Runner self-hosted|Runner]] va a poder ejecutar comandos en tu red local y para poder conectarse usará *"secretos"*. Además estarás instalando paquetes de terceros que no son 100% seguros. 

Para eso tenemos métodos para defendernos, las 4 reglas de seguridad.

## El filtrado es **búsqueda** y **censura**

> Cuando indicas en **CI/CD** que algo es un secreto, lo que hace GitHub es buscar dicha palabra clave y usando base64 lo cifra y censura con asteriscos (\*).

Pero esto abre una ventana peligrosa, si cualquier **job** usa:
```YAML
- run: echo "${{ secrets.DEPLOY_KEY }}" | base64
```

>[!DANGER] Claves expuestas!!
>Ahora se puede ver tu clave y al estar conectado a tu runner **PUEDE CONECTARSE Y HACER CAMBIOS CON TU KEY.**

## 4 reglas de seguridad

>Ahora que nuestro pipeline puede producir cambios reales y hasta destructivos, tenemos que priorizar su seguridad (**DevSecOps**). 

Las siguientes 3 reglas nos ayudan a disminuir esa superficie de ataque;
### 1. Job = **Treath insider**

Cuando un job se ejecuta este hereda todos los secretos que le das a ese job y **todos los secretos declarados en el workflow.

- Para muchos cambios que realizarás con [[08 - Continuous deployment (CD)|CD]], estos necesitarán de credenciales y tokens, por lo que usar variables de entorno "*env*" será inevitable.

>[!DANGER] Esto incluye lo que los paquetes de terceros pueden ver!!**

>[!TIP] Solo secretos necesarios
>Precisamente esto nos da la pista, en lugar de hacer un workflow con todos los secretos de base, le damos únicamente los que va a necesitar el job.

- Para memorizar: *El job solo necesita los secretos que dicho job va a usar*

Como nota, GitHub ya aplica dicho principio en un caso específico: **los forks**. Estos mismo no reciben tus *secretos* por que no son código seguro.

```YAML
jobs:
  tests:                      # instala dependencias de terceros: sin secretos
    runs-on: ubuntu-latest
    steps: [...]

  desplegar:
    needs: tests
    runs-on: [self-hosted, lan]
    env:
      API_TOKEN: ${{ secrets.API_TOKEN }}   # solo aquí
    steps: [...]
```
### 2. Mínimo privilegio por **token**

Por cada llamada a tu *workflow* se realizan acciones específicas, no todos los *job* necesitan realizar cambios importantes, algunos solo necesitan leer.

- Github nos permite definir un permiso general y modificar los permisos por cada workflow.

>[!TIP] Regla general y regla individual
>Usando este mismo feature podemos definir un permiso de solo lectura para todo el workflow y darles permisos más invasivos a los job que lo requieren:
>- **Workflow** = Mínimo privilegio
>- **Job** = Permisos granulares

```YAML
permissions:
  contents: read          # todo el workflow: solo leer
jobs:
  publicar_release:
    permissions:
      contents: write     # solo este job puede escribir
```

### 3. El **lugar** de **residencia**  de tus **secretos** importa

Cuando tenemos un [[06 - Runner self-hosted|Runner]] self-hosted entramos unas variables adicionales al no usar siempre *GitHub Secrets*: 
 
 1. Las claves no prometen ser **efímeras**
 2. Algunos secretos viven dentro de este mismo host

Por lo que tenemos que contemplar dos escenarios posibles y que debe de cuidar tus **jobs**:

||En _GitHub Secrets_|En la máquina del runner (tu caso: `~/.ssh` de `gha-runner`)|
|---|---|---|
|Quién lo guarda|GitHub, que lo inyecta en el job|Solo tu Arch; nunca pasa por GitHub|
|Riesgo|Cualquier job que lo reciba puede sacarlo|Cualquier job que corra **en ese runner** puede leerlo|
|Defensa|Darlo solo a un job (regla 1)|Que solo los jobs de despliegue usen ese runner; nada de código de terceros allí|

### 4. De **dónde** se puede y de **dónde** no

Esta regla abarca el despliegue en servidor dónde se usarán **claves SSH**

>[!TIP] Si se comprometen las llaves, limita la entrada
>Aun con llaves comprometidas, si limitas en `authorized_keys` del usuario `deploy` a solo conectarse con una dirección IP específica (`from="192.168.x.x" ssh-ed25519 AAAA... deploy lab`) no pueden conectarse a tu servidor de forma directa a menos que comprometa también el runner.

### Una regla no obligatoria

Finalmente, una clave no puede ser comprometida si no vive en el mismo espacio, opciones como OIDC en AWS nos permite entregar credenciales temporales que caducan en minutos.