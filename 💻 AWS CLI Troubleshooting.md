---
notion-id: 2cd4387cb6f380658b82d84e195b0b51
---
## 1. Un grupo no es “the way” (Diferencia entre path y group)

A la hora de crear usuarios en el IAM de AWS, es necesario conocer que es un path y que es un grupo, que son muy diferentes:

- **Path:** Es una clasificación interna del sistema, este sirve para arn, y no es un grupo es solo una division de carpetas
- **Group:** Un conjunto de usuarios con policies especificas.

## 2. El ADN de AWS (ARN’s)

Cuando queremos referirnos a recursos de AWS necesitamos ser expertos en genética informática y buscar por su ARN, recuerda **P**lay **S**tation **R**uns **A**strobot, **R**oblox, **R**esident:

- **P**artition
- **S**ervice
- **R**egion
- **A**ccount-id
- **R**esource-type
- **R**esource-ID

## 3. Mal día para odiar la documentación. (Documentación constante)

Cuando usamos el CLI dentro de AWS, es importante tener la documentación a un lado, ser renuente a ello es como querer montar a caballo sin montura, se puede, pero con muchísima practica y aun así puedes lastimarte. Por ello, aquí hay algunos commandos interesantes:

- **Manejo de EBS** - Estos comando son para conrolar el flujo de trabajo para la creacion de EBS desde el CLI.
    
	Cualquier comando con `volume` como base, es EBS en la mayoria de las situaciones.
    
	Crear un volumen: `aws ec2 create-volume` (Se usan las flags para indicar info):
    
	- `--volume-type` - El tipo de volumen del disco de memoria.
	- `--size` - El tamaño que tendrá .
	- `--availability-zone` - El AZ donde sera creada.
	- `--encrypted` - Opcional pero util para la seguridad
	- `--tag-specifications` - Para poder darles titulo a los volúmenes, les ponemos un “tag”
- **AMI’s** - Para el manejo de AMI dentro de AWS, casi todo el comando que diga “images”
    
	tendrá relación con el manejo de AMI’s.
    
	Crear una AMI: `aws ec2 create-image` (Los flags, de nuevo, serán los descriptores):
    
	- `--instance-id` - El id de la instancia donde se tomara el AMI base.
	- `--name` - El nombre de dicha AMI
	- `--description` - Es importante que si usemos una descripcion, esto para evitar tener contenido innecesario en la nube.
- Para conocer info sobre nuestros **securities groups** - `aws ec2 describe-security-groups`
	- Se pueden usar varias flags, por ejemplo si queremos solo la info de un solo grupo se usa el flag `--filters` seguido de nuestros filtros, en este caso `"Name=group-name, Values=nombre-del-grupo"`
- Para asignar una tag a un security group - `aws ec2 create-tags --resources <IDgroup> --tags Key=<KeyName>,Value=<TagName>`

  

## 4. Los teoría de la superposición wildcard (Usos de los wildcards)

Cuando venimos de Linux y mas exactamente del CLI de Linux, lo normal es estar acostumbrado al termino “wildcard” y sus distintos usos. Sin embargo, a diferencia de Linux, en AWS el uso de los wildcards es diverso.

- Para el uso del flag `--query` es usual que el wildcard se use dentro de unos corchetes [*], esto indica que la query a buscar esta dentro de cada uno de los elementos de la lista (arrays). Así puede acceder a los elementos del array sin perderse en el camino.

## 5. JMESpath? Mas bien PAINpath (JMESpath tutorial)

JMESpath es una herramienta de queries que vamos a usar todo el tiempo, de verdad, TODO el tiempo. Esto debido a que como SQL, es una potente herramienta a la hora de analizar JSON, su sintaxis nos permite acceder a datos específicos desde la CLI, filtrando el montón de datos que no nos servirían para ciertas tareas especificas.

> Como tal es fácil de usar, lo difícil es sacarle el máximo provecho.

Por ello aquí va unos tips para usarlo bien:

- **Los corchetes** “[ ]” **-** Algunas veces, los contenidos dentro del JSON vendrán con arrays e igual que en un lenguaje de programación, los corchetes nos servirán para acceder al elemento en el indice provisto entre ellas.
- **El rebelde wildcard** “*****” **-** Es justo para el dato anterior, si nosotros solo queremos acceder a todos los elementos de la lista (ya sea porque no sabemos el indice o por vagos), usamos el wildcard “*****” entre los corchetes, así JMESpath lo reconoce solito.
    
	Sintaxis: `Estancias[*].InstanceId`
    
- **Llaves del orden** “**{}**” - Estos caracteres dentro del contexto de JMESpath, nos sirven para dar un “alias” a la info solicictada del JSON, es decir, para que al dar el output nuestro CLI escupa una tabla ordenada.
    
	Sintaxis: `{Llave_Decorada_Y_Entendible:Dato_A_Extraer}`