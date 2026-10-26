---
tags:
  - yaml
  - serialization
  - language
aliases:
  - YAML Language
---
# YAML (The DevOps Serialization language).

Funcionando como un lenguaje de serialización, hablaremos de YAML y su utilidad en [[00 - 1️⃣ MOC CI-CD|CI/CD]], [[|Docker]], entre otros.

## Serialization language

YAML es un lenguaje de serialización, lo que que quiere decir que su estructura es principalmente del tipo:

```YAML
YAML:
	- Description: serialization-language
	  Type: Key-Value
	  Structure: "Idented and spaced as python"
```

- La razón por la que es tan usada, es por su facilidad para interpretar su contenido por su cercanía con el lenguaje humano.

>[!tip] Serialization language meaning
>Un lenguaje de **serialización** es aquel que permite a otro lenguajes, **interpretar** su data.
>Otros lenguajes de serialización son: **JSON** y **XML**
>

---
## Where to find YAML (Usages)

YAML es uno de los lenguajes más usados dentro de DevOps, lo sueles encontrar en:

```text
1. Kubernetes -> Orquestación
2. Docker -> Empaquetado
3. Ansible -> Configuración de servidores
4. Prometheus -> Seguridad en pipelines
5. Entre otros.
```

---
## YAML Syntax

#### La **syntax más básica** de YAML es del tipo **key:value**:

```YAML
app: user-authentication
port: 9000
version: 1.7
```

### También permite **comentarios**:

```YAML
# This is a comment
app: user-authentication
port: 9000
version: 1.7
```

#### Por otra parte también acepta **objetos**. Para poder crear un objeto, tienes que crear el nombre del objeto y sus valores identados:

```YAML
microservice: # This is a object
	app: user-authentication
	port: 9000 # And this is the values for the object
	version: 1.7
```

>[!warning] Identation
>YAML al igual que python, es muy estricto con su identación, si no está identado, YAML piensa que es un error.

#### Podemos tener **listas** dentro de YAML, para indicar una lista, usamos el "-" por cada objeto en la lista:

```YAML
microservices:
	- app: user-authentication # This is a list
	  port: 9000
	  version: 1.7
	  
	- app: database-conection # This is another list
	  port: 8080
```

>[!warning] Identation Again
>Para que YAML lo reconozca como parte de la lista, la identación tiene que coincidir con el primer concepto después del "-"

#### Otro dato permitido son los **booleanos**, se pueden encontrar en formato de:
	- true - false
	- on - off
	- yes - no

```YAML
microservices:
	- app: user-authentication
	  port: 9000
	  version: 1.7
	  
	- app: database-conection
	  port: 8080
	  deployed: yes # This is boolean
```

#### Es posible tener **listas dentro de las listas**:

```YAML
microservices:
	- app: user-authentication
	  port: 9000
	  version: 1.7
	  
	- app: database-conection
	  port: 8080
	  deployed: yes
	  tables:
		  - users # This is a nested list
		  - conections
```

#### Para **listar valores** simples existen más métodos que solo colocar "-", también **se pueden usar los corchetes "[ ]"**

```YAML
microservices:
	- app: user-authentication
	  port: 9000
	  version: 1.7
	  
	- app: database-conection
	  port: 8080
	  deployed: yes
	  tables: [users, conections]
```

#### Cuando queremos escribir en **multilinea** dentro de YAML, **usamos el "|" para interpretar saltos de línea**

```YAML
multilineString: |
	this is a multiline
	string
```
#### Igualmente para **interpretar una línea completa** que es dividida en **multilínea** para mejor comprensión usamos **">"**

```YAML
multilineString: >
	this is a single line
	string
```

#### Para interpretar **variables del entorno** usamos el signo de **"$"**:

```YAML
command: 
	- /bin/sh
	- -ec
	- >-
	  mysql -h 127.0.0.1 -u -root -p$MYSQL_ROOT_PASSWD -e 'SELECT 1'
								#	^
								#	Signo de dolar
```

#### También podemos interpretar **placeholders** usando los dos brackets **"{{  }}"**

```YAML
metadata:
	name: {{ .Values.service.name }}
```

#### Finalmente, podemos tener **múltiples entradas YAML** dentro de un solo archivo usando simplemente las 3 líneas **"---"**:

```YAML
apiVersion: v1
kind: ConfigMap
metadata:
	name: mosquitto-config-file
data:
	mosquito.conf: |
		log_dest stdout
		log_type all
		log_timestamp true
		listener 9001		
--- # Este es otro archivo interno
apiVersion: v1
kind: Secret
metadata:
	name: mosquitto-secret-file
type: Opaque
```
