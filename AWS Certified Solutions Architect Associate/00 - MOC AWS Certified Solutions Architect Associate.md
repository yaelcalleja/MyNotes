Cada nota del curso de Udemy para la respectiva certificación.

# AWS Regions

AWS tienen regiones por todo el mundo y cada region tiene su respectivo nombre, una region es una reunion de data centers. Gran parte de los servicios de AWS son region-scooped.

## Como elijo la region de AWS?

La respuesta es **depende**, hay distintos factores que nos ayudaran a conocer cual es la mejor opción:

### **1. Compliance (Tratados):**

Los datos nunca cambian de region sin tu permiso explicito.

### **2. Proximity to client region (Proximidad)**:\

Reduce la latencia del servidor

### **3. Available services (Disponibilidad):**

No todos los servicios se encuentran disponibles en cada region.

### 4. Pricing (Precio):

Cada region tiene un precio único y es fácilmente consultable en la pagina oficial.

## Availability zone (Sitios disponibles)

Los sitios disponibles de AWS suelen clasificarse en regiones y cada region tiene como mínimo 3 sitios disponibles (el máximo suele ser 6).

- Cada una de las zonas disponibles son uno o mas data centers con electricidad, internet y conexión.
    
	**Aquí un ejemplo imaginario:**
    

|**AWS Region: Sydney**|**Region**: ap-southeast-2|**Data centers per zone**|
|---|---|---|
|Available zone 1|ap-southeast-2a|1|
|Available zone 2|ap-southeast-2b|2|
|Available zone 3|ap-southeast-2c|2|

- Cada sitio esta separada la una de la otra, eso crea un sistema aislado de errores, si uno falla, los demás prevalecen.
- Todos los sitios están conectados con un internet con alto ancho de banda y minima latencia.

Finalmente, **el conjunto de cada uno de los sitios disponibles, con sus respectivas características conforman en su totalidad una region.**

# AWS Console

Como pequeño tour por la consola de AWS tenemos que saber que tiene tanto:

### Servicios globales:

- Identity and Access Management (**IAM**).
- Route 53 (**DNS service**).
- CloudFront (**Content Delivery Network)**
- WAF (**Web Application Firewall**)

### Region-scoped services:

- Amazon EC2 (**Infrastructure as a service**).
- Elastic Beanstalk (**Platform as a service**).
- Lambda (**Function as a service)**
- Rekognition (**Software as a service**)

## IAM: Users & groups

Las siglas son el acronimo de **Identity and Access Management** y es un **servicio** del tipo **global** cuya responsabilidad es **definir los grupos, usuarios y permisos** que tendrán estos últimos**.**

### Estos son unos detalles a considerar:

- Siempre se creara una cuenta _**root**_ y **no debe de usarse o compartirse.**
- El uso de la cuenta _**root**_ es exclusiva para el setup de tu usuario.
- Como dice el dicho, la mujer, el caballo y la cuenta de AWS, no se comparten compa (lo mismo para las Access keys).
- Asigna los roles para los services de AWS.
- Audita tus usuarios, pa que les das poder si con uno se corrompen.
- I have a AWS services, i have a Role mmmm, Roles is for AWS Services.
- I have a User, i have a Policy mmmm, Policies is for users.
- Crear nuevos usuarios es fundamental, lo usuarios ademas pueden agruparse.
- Los grupos solo contienen otros usuarios, no grupos.
- Un usuario puede pertenecer a mas de un grupo en conjunto.
- No todos los usuarios pertenecen a un grupo necesariamente (aunque es considerado mala practica).

Este apartado es muy similar a la parte de creación de usuarios en Linux;

> Creas usuario, otorgas permisos, lo añades a grupos y le das contraseñas.

Solo que aquí **los crearemos con un JSON** que se suele llamar _“policies”_, y que no **es** mas que **un documento que plasma** como se va a manejar los **nuevos usuarios/grupos** y que **tipos de permisos** tiene para usar ciertos servicios.

Es importante usar siempre l**a menor cantidad de permisos posibles** para un usuario para así mantener la integridad de la maquina.

**OJO:** El proceso de creación de usuarios es relativamente simple con la GUI (guided user interface), pero es importante conocer que usualmente se hará uso de la CLI (command line interface)

### IAM Policies inheritance

Cuando hablamos de policies anteriormente, decíamos que era un tratado donde se expedían los permisos de cada grupo o usuario. Ahora profundicemos en el concepto de policies:

Usualmente buscaremos otorgar nuestras policies a grupos de personas que comparten el departamento, es decir, que **Juan** y **Ramona comparten policies porque son del mismo grupo** creado para su departamento, que puede ser por ejemplo mecánica.

Sin embargo, es probable tener unos cuantos cabos sueltos (aunque se considera mala practica), los cuales no pertenecen a ningún grupo en especifico, para ello aplicaremos las **policies inline,** que es la forma fresa de decir,

> _“Este wey tiene sus propias reglas, es el patron o que?”_

Finalmente, esta claro que pueden haber casos especiales (y los habran) donde una sola persona puede pertenecer a mas de un grupo, entonces dicha persona hereda las policies de ambos grupos.

### IAM Policies Structure

La estructura del archivo JSON que usaremos a la hora de crear nuestras policies es la siguiente:

```jsonc
// OJO: JSON real no acepta comentarios. Para pegarla en IAM, borra todas las líneas con //
{
  // Versión del LENGUAJE de policies, no la fecha en que la escribiste.
  // Siempre "2012-10-17" (la vieja "2008-10-17" no soporta variables como ${aws:username}).
  "Version": "2012-10-17",
  "Statement": [
    {
      // 1) Ver instancias. Allow simple, sin condición.
      "Sid": "VerInstancias",
      "Effect": "Allow",
      "Action": "ec2:Describe*",          // El * cubre DescribeInstances, DescribeVolumes, etc.
      "Resource": "*"
    },
    {
      // 2) La identidad ABRE la puerta. Sin este Allow todo queda en Deny implícito.
      "Sid": "AdministrarInstancias",
      "Effect": "Allow",
      "Action": [
        "ec2:StartInstances",
        "ec2:StopInstances",
        "ec2:TerminateInstances"
      ],
      "Resource": "*"
    },
    {
      // 3) Deny + condición negativa (doble negación).
      // Se lee: "NIEGA terminar instancias SI NO hay MFA". Con MFA no se activa y gana el Allow de arriba.
      "Sid": "SinMFANoTerminas",
      "Effect": "Deny",
      "Action": "ec2:TerminateInstances",
      "Resource": "*",
      "Condition": {
        // BoolIfExists y NO Bool: con access keys de largo plazo la llave aws:MultiFactorAuthPresent
        // ni siquiera viene en la petición. Con "Bool" el Deny no aplicaría (hueco de seguridad);
        // con "BoolIfExists", si la llave no existe cuenta como cumplida y el Deny SÍ aplica.
        "BoolIfExists": { "aws:MultiFactorAuthPresent": "false" }
      }
    },
    {
      // 4) "Solo desde la oficina". Se lee: "NIEGA TODO SI la IP NO es la de la oficina".
      "Sid": "SoloDesdeLaOficina",
      "Effect": "Deny",
      "Action": "*",
      "Resource": "*",
      "Condition": {
        // NotIpAddress: se cumple cuando la IP de origen NO está en el rango.
        "NotIpAddress": { "aws:SourceIp": "201.150.10.0/24" },
        // Dos llaves en el mismo Condition = AND (se tienen que cumplir las dos).
        // Varios valores dentro de UNA llave (ej. una lista de IPs) = OR.
        // ViaAWSService false: solo aplica a llamadas que TÚ haces directo. Sin esto rompes
        // servicios que llaman a otros por ti (CloudFormation, EBS usando KMS...), porque salen de IPs de AWS.
        "Bool": { "aws:ViaAWSService": "false" }
      }
    }
  ]
}
```

Sus contenidos son:

- **Version:** La versión del lenguaje de policies (no la fecha en que la escribiste); siempre `"2012-10-17"`.
- **ID (**opcional**):** Es un identificador de las policies.
- **Statements** (obligatorio): Esta es la parte principal, son los permisos de nuestro sitio y este también consiste en varias partes:
	- **Sid (**opcional**):** Un identificador del statement.
	- **Effects:** Este es justo la parte donde las policies nos dan el dato de lo que se puede (o no) hacer.
	- **Principal:** El usuario/cuenta/rol al que se le aplicaran dichas policies. Ojo: solo va en **resource-based policies** (bucket policy, trust policy de un rol, key policy); en las policies de usuarios/grupos/roles no se pone porque el principal es quien tiene la policy pegada.
	- **Actions:** Una lista de acciones que las policies permiten o deniegan.
	- **Resources:** Una lista de recursos a los que esta acción sera aplicada.
	- **Condition (**opcional**):** Como lo menciona su nombre, es una condicion que dicta _cuando_ se aplican dichas policies.

  

  

### IAM Security

Para cuidarnos de cualquier ataque que comprometa nuestro sistema usaremos dos métodos de protección que son bastantes útiles:

1. **Password Policy**: Este método de defensa busca darnos contraseñas fuertes .

Buscamos utilizar una buena cantidad de métodos de seguridad para las contraseñas;

- Mínimo de longitud
- Requerimientos de caracteres especiales
- Permitir a todos los usuarios IAM cambiar sus propias contraseñas
- Contraseñas que se expiran
- No reciclar contraseñas pasadas

> _contraseñas fuertes = mayor seguridad_

2. **Multi Factor Authentication (MFA):** Existen dos sectores especialmente preocupantes en nuestra nube, el perfil **root** y los usuarios con permisos **IAM.**

Es por ello que, **por lo menos,** deberíamos incluir el MFA en sus perfiles, solo así nos protegemos de no comprometer nuestro servidor con un hackeo, ya que

> Aun si tienen la password, no tienen el device.

Es decir, el MFA es un device (dispositivo) que el usuario tiene y que en caso de nuevos inicio de sesión no autorizados, necesiten pasar por el filtro del dispositivo antes de dar acceso.

Y, cuales son los MFA’s disponibles em AWS?

Ahí te van:

1. **Virtual MFA device:** Una app (google authenticator, authy,etc) que genera tokens fluctuantes para el inicio de sesion.
2. **Universal 2nd Factor (U2F) Security key:** Una llave con chip (medio físico) el cual contiene esta segunda llave de autenticidad.
3. **Hardware Key Fob MFA Device:** Un dispositivo tipo token provisto por Gemalto.
4. **Hardware Key Fob MFA Device for AWS GovCloud (US):** Un token similar al anterior pero únicamente para instituciones gubernamentales.

En entornos **Enterprise**, a veces se guarda el código QR o la "seed" del MFA en una bóveda de seguridad (tipo 1Password o Vault) por si las moscas, aunque rompe un poco la regla de "algo que tienes".

### IAM Roles for services

Debemos tomar en cuenta que, a la hora de crear nuestros servicios en AWS, algunos de ellos necesitaran de permisos especiales y un par de ajustes personales, para evitar la fatiga de ir uno por uno, les asignaremos permisos por medio de **roles.**

> Estos **no son policies**, no es para RH, **los roles son para los services de tu nube**.

Por ejemplo si EC2 necesita permiso para leer algunas policies de IAM, en lugar de otorgarle una policy personalizada full HD 4k, le otorgamos un rol de IAM.

Algunos de los roles mas comunes son:

- EC2 Instance Roles
- Lambda Function Roles
- Roles for CloudFormation

### IAM Security tools

Algunas de las herramientas que IAM nos entrega para la seguridad de la infraestructura son:

- **IAM Credentials Report (account level)**: Tal cual lo dice su nombre, cuantas cuentas tienes, con que usuarios y que status tienen sus credenciales de inicio de sesion.
- **IAM Access Advisor (user level):** Nos ayuda a ver cuales usuarios tienen cuales permisos y cuando los han usado.

## EC2

EC2 es uno de los servicios fundamentales de AWS, sus siglas son de **E**lastic **C**ompute **C**loud y es como tal, la infraestructura como **servicio.**

> Esta es la parte interesante de todo lo que venimos viendo hasta este punto, es aquí donde AWS ofrece un servicio que permite colocar tus servidores arriba en la nube.

Algunos de sus servicios son;

- Renta de VM “virtual machines” (EC2).
- Almacenamiento de data en virtual drives (EBS).
- Distribuyendo carga a lo largo de las machines (ELB).
- Escalar los servicios usando un auto-scaling group (ASG)

### EC2 sizing & configuration options

Entre las variadas opciones que EC2 nos proporciona, estas son algunas de las partes a configurar a la hora de crear nuestras instancias:

- **Sistemas operativos disponibles**: Linux, Windows y Mac OS
- Potencia del **CPU** y cuantos núcleos para la computación.
- Cuanta **RAM** necesitamos.
- Espacio que disponemos para almacenar la info, sus formatos pueden ser;
	- Network-attached (EBS & EFS)
	- Hardware (EC2 instance store)
- La tarjeta de red que deseamos para nuestra maquina, así como la IP publica.
- Las reglas del Firewall: security group.
- La configuración del **bootstrap** script (**configure at first launch**): EC2 user data

### EC2 User data

Esto es prácticamente el boot de cualquier Linux aplicado a la nube jaja, es, configurar el script que se ejecuta al encender las VM y le da indicaciones al sistema de lo que debe correr como primera instancia para que el resto del sistema funcione.

> Ya te la sabes, lo típico; (Los procesos, decirle al systemctl que servicios debe prender, buscar la imagen de arranque, configurar los drivers, etc.)

### EC2 Instances Types

EC2 tiene actualmente 6 clases diferentes de instancias :

- **General purpose (M):** Como lo dice su nombre, es un balance entre todos sus recursos, esta hecha para un uso general, no tiene una especialidad en si.
- **Compute optimized (C):** Este tipo de instancia busca darte buen poder de computación (CPU), para poder realizar tareas pesadas.
- **Memory optimized (R):** Como lo dice el nombre, este tipo de instancia tiene una cantidad considerada de memoria, le da la posibilidad de procesar grandes volúmenes de data a la maquina.
- **Accelerated computing (P):** Se caracteriza por usar hardware acelerado o co-procesadores, para realizar cálculos pesados.
- **Storage optimized (I or D):** Creadas con baja latencia en su almacenamiento y acceso O(1) por segundo, están diseñadas para aquellas maquinas que requieren acceder y/o escribir a datos en la memoria constantemente.
- **HPC optimized (Hpc):** Por sus siglas “high performance computing” es tal cual un **pc con una gran capacidad.**

Y este mundo es como el de las tarjetas gráficas, para conocer el poder actual de una maquina, se hacen usos de nomenclaturas todas raras. Por ejemplo, la maquina **m5.2xlarge**:

> **m** = Clase de la instancia.

> **5** = La generación de la maquina ( es como la serie de maquina, series rtx 5000, pues igual)

> **2xlarge** = El tamaño interno de la instancia.

### Security groups

Este es nuestro firewall, aquí es donde definimos a que trafico le permitimos entrar a nuestras instancias, estos security groups se encargan de regular el acceso a los puertos, los rangos de IPv4 e IPv6 que son admitidos, el control del trafico exterior al interior de nuestra instancia (inbound network), el control del trafico del interior de nuestra instancia al exterior (outbound network).

Asi es como se ve un security group:

|Type|Protocol|Port Range|Source|Description|
|---|---|---|---|---|
|HTTP|TCP|80|0.0.0.0/0|test http page|
|SSH|TCP|22|122.14.16.85/32||

Estos son algunos detalles a considerar:

- Solo contienen **allow** rules.
- Se pueden asignar las reglas tanto por direcciones IP como por security groups.
- Se pueden añadir a varias instancias
- **Están atadas a una region**.
- Es buena practica tener **un** solo **security group por SSH access.**
- Si la aplicación arroja time out , es probablemente un problema con los security groups.
- Si la aplicación rechaza la conexión (connection refused), entonces es tema de la app no de los security groups.
- Todo el “inbound traffic” esta bloqueado por default.
- Todo el “outbound traffic” esta permitido por default.


### SSH Connection

Cuando nos queramos conectar a nuestra instancia en EC2, usamos la conexión SSH (Secure Shell) para interactuar con ella, es un ssh como cualquier otro, pero con la diferencia que ahora nos conectamos a la dirección IP publica de la instancia y que usaremos el permiso descargado.

Los datos a considerar son;

- Se conecta al IP publica de la instancia
- Su puerto suele ser el 22

> Las conexiones por este puerto suelen estar limitadas, es conveniente buscar en los security groups antes de intentar hacer la conexión.

- A la hora de conectarnos, usaremos el user “ec2-user” (Leer **extras; El buen Amigo IAM).**
- No podemos olvidar usar la flag -i + archivo de permiso, de lo contrario, timeout.
- Ademas de tener los permisos correctos de la key (Solo de lectura para el owner).

### EC2 Instances Purchasing Options

EC2 tiene distintos tipos de instancias para poder adaptarse a las necesidades de cada cliente, claro, con esta diferencia en los tipos, vienen las diferencias en los precios;

  


  

Veamos una a una, sus funciones;

- **On-Demand Instances:** Pagas por lo que usas, con Linux y Windows se paga por segundo desde el primer minuto que se lanza la instancia, en cualquier otro SO se paga por hora y tiene el coste mas alto y no tiene cobro por adelantado. Se recomienda sobre todo para algún proyecto de termino corto y cargas de trabajo ininterrumpidas, donde no conoces como se comportara la app.
- **Reserved Instances:** Tienes un contrato por tiempo limitado de tu instancia, tiene un 72% de descuento en comparación con el modelo **On-demand.**
    
	- Estas reservando atributos específicos de la instancia (Tipo de instancia, region, tiempo de pertenencia de la instancia, OS,)
	- Tienen tiempos de reservacion de 1 a 3 años y a mayor sea el tiempo de reserva, mayor el descuento.
	- Tienen las instancias reservadas por zonas.
    
	Están pensadas para aplicaciones fijas (como bases de datos) y si en algun momento dejas de necesitarla, puedes venderla por marketplace.
    
- **Saving plans:** Se obtiene un descuento de acuerdo al uso continuo y extendido de la instancia, creado para un cierto tipo de uso ($10/hour por 1 o 3 años), el uso de instancias EC2 detrás del **saving plan**, da como resultado un costo **On-Demand.** Están estrictamente ligadas a un tipo de familia de instancia y AWS region. Suele ser flexible con:
	- El tamaño de la instancia. (m5.xlarge)
	- Sitema operativo (OS).
	- Pertenencia (Host, dedicated, default)
- **Spot Instances:** Estas instancias rondan un descuento de alrededor del 90% en comparación del **On-Demand**, esto las posiciona como una opción económica, sin embargo, tienen un gran pero, y es que si alguien compra esa misma instancia en un precio mas alto, tu instancia sera terminada en ese mismo momento. Se suelen recomendar para cargas de trabajo que puedan resistir fallos, no para trabajos indispensables (tales como bases de datos).
- **Dedicated Hosts**: Esta es la opción mas cara por diferencia, es, en esencia, un server dedicado únicamente a ti y/o tu empresa. Su costo puede ser calculado por modelos:
    
	- **On-Demand**
	- **Reserved**
    
	Suele ser usado cuando tenemos un modelo de licencias complejo (BYOL- Bring Your Own License) y cuando una compañía tiene regulaciones fuertes o alguna necesidad a cubrir.
    
- **Dedicated instances:** Corren en hardware dedicado a ti, puede compartir hardware con otras instancias desde la misma cuenta y no tienes el control del instance placement.

Estas ultimas pueden parecerse bastante, pero aquí hay algunas diferencias:


- **Capacity Reservation:** Reservas instancias **On-Demand** en un especifico AZ (amazon zone) por la duración que desees, siempre tienes acceso a la capacidad de la instancia EC2 cuando lo necesites, no tienes un acuerdo de longevidad (puedes cancelar cuando quieras).
    
	Combina instancias regionales reservadas con **saving plans**, para tener beneficios de descuentos.
    
	Tienes cargos **On-demand** enciendas o no tus instancias.
    

Como elijo la mejor opcion?


### Placement Groups

Sirve como el decorador de interiores, los placement groups se dedican a indicar como queremos que nuestras instancias se coloquen entre si (de forma fisica).

- Queremos que dos instancias estén juntas para agilizar la latencia? Usamos la opción **Cluster**, que deja las instancias en un solo “rack” (available zone).
	- Corremos el riesgo que si se cae la zona, se nos cae todo el changarro entero.
	- Se usa en supercomputadoras, cálculos matemáticos pesados, Machine learning.
- Queremos diversificar? Que cada instancia tenga un lugar distinto en las available zone? Usamos la opción **Spread.** Si se cae una maquina, las demás siguen en pie.
	- Solo puedes tener 7 instancias por available zone
	- Se usan en aplicaciones fundamentales que no pueden caerse.
- El grupo **Partition,** este es un punto medio de las dos anteriores, agrupas las instancias en un solo punto, esos grupos **si** están juntas, pero cada grupo tiene su propio available zone.
	- Suelen usarse para sistemas distribuidos que pueden fallar.
	- Sus usos son mayormente para Big Data.

Hay un cheat sheet para este tema y es:

Si dice “Baja latencia / HPC (High Performance Computing)” → Cluster.

Si dice “Fallo de hardware critico / Alta disponibilidad” → Spread

Si dice “Hadoop / Kafka / Big data” → Partition

### Elastic Network Interfaces

Son logical components en una VPC (Virtual Private Cloud) que representan una tarjeta de red virtual. Es la tarjeta de red que permite a tu interface tener dirección IP, dirección MAC y securities groups (el firewall).

Que lo diferencia de una tarjeta de red física común y corriente?

Para empezar que su existencia es plena de maquina, no es que manipules una tarjeta de red real como tal, es que manipulas una tarjeta de red que puede ser “elástica” y virtual, es decir, que puede ser asignada en una instancia y reasignada a otra instancia sin ningún problema (conserva sus reglas).

Sin embargo, es probable que necesitemos configurar el SO de la instancia para que la reconozca, pero nada que un día normal dentro de Linux no sea.

Ademas es importante saber que:

> Pertenecen a **una** available zone, no puedes llevarla a otro lado. Y la interfaz _eth0_ es creada por default y NO se puede reasignar de la instancia

Finalmente, es bueno recordar que cuando queremos que nuestra instancia se detenga en sus procesos, debemos declarar que es lo que buscamos:

- **Stop** - Apaga la instancia y borra el contenido de la RAM
- **Terminate** - Es borrar todo, peligroso!
- **Hibernate** - Deja todo como esta (la data en la RAM), disminuye el consumo de energia, y se prepara para cuando queramos iniciar la instancia de nuevo.

> Nota: Para poder hibernar es necesario que nuestro **root volume** se encuentre **encriptado**, esto para proteger la integridad de nuestros sistemas

## EC2 Instance Store

A diferencia de las AMI’s que tienen un buen pero limitado rendimiento, las EC2 instance store son discos de almacenamiento con alto rendimiento.

- Mejor **rendimiento** del tipo **I/O**
- Pierden su data una vez elegida la opción “terminated” (**Efímeros**).
- Buenos para el **buffer, cache, scratch data o contenido temporal.**
- Riesgo de **perder la data si falla el hardware**.
- Los backups son tu responsabilidadd

## EBS Volume & EFS

Este viene de las siglas “Elastic Block Volume”, y es como tal un disco de memoria que tu puedes asignarle a una instancia en AWS. Nos permiten contener la data de la instancia, inclusive despues de terminarla.

- Solo pueden ser asignado a una sola instancia a la vez.
- Estan atadas a una availability zone.
- Es un dispositivo digital de internet, no uno fisico, lo que que tengan un poco de latencia.
- Como es un volumen que se puede retirar, puede ser quitado de una instancia y atado a otra instancia.
- El EBS volume generado por default, tiene la característica de que se borrara cuando la instancia sea terminada, los que tu creas, no (esto debido a la opcion “Delete at terminate”).

Podremos pensar en EBS volume como una memoria USB virtual.

### EBS Snapshots

Es el backup de tu EBS volume en ciertos momentos en el tiempo.

- No es necesario hacer un detach del volumen para hacerlo, pero es recomendable.
- Se pueden copiar snapshots atraves de las AZ o regiones.
- Se pueden mover las snapshots normales a snapshots archivadas que cuestan un 75% menos.
	- Mover las snapshots hace que para restaurar lo archivado, te tome de 24 a 72 horas.
- Las snapshots tienen su propia recycle bin, asi si decides borrar EBS pero despues te arrepientes, puedes restaurar ese EBS en un periodo especifico del tiempo (de 1 dia a 1 año).
- Forzamos a que la inicialización de una snapshot no tenga nada de latencia en el primer uso.

## EBS Volume types


- **gp (2/3)** - General Porpuse, Boot volumes, 1gb - 16tb.
- **io (1/2)** - High performance, Boot volumes, 4gb - 65 tb. Soporta EBS Multiattach.
- **stl** - Bajo costo, mas accesibilidad, 125gb - 16 tb
- **scl** - Bajo costo, menos accesibilidad, 125gb - 16tb

## Adicionales de EBS

- Los volúmenes de EBS (Que son compatibles), se pueden conectar a mas de una instancia EC2 dentro de una AZ.
- Se pueden encriptar los volumenes de EBS y generan muy poca latencia, por lo que es recomendable
	- Creas una snapshot
	- La encriptas
	- Creas un volumen de ella
	- Lo conectas a la instancia

## EFS

Es una memoria dentro de la red, que es flexible:

- Es multizona.
- Alta disponibilidad
- Costosas
- Solo compatibles con Linux

Tienen distintos tipos de rendimientos y almacenamientos:

- **EFS Scale - 1**0gb + /s throughput
- **Performance Mode -** General purpose, Max I/O.
- **Throughput Mode -** Crece o desentrena basado en la carga de trabajo

## EFS vs EBS

|   |   |   |
|---|---|---|
|**Característica**|**💾 EBS (Elastic Block Store)**|**📂 EFS (Elastic File System)**|
|**¿Qué es?**|Disco Duro de Red (USB Virtual).|Carpeta Compartida de Red (NAS).|
|**Disponibilidad**|**AZ Locked** (Atrapado en una zona).|**Regional** (Vive en todas las zonas).|
|**Conexiones**|1 Instancia a la vez (Generalmente).|1000s de Instancias a la vez.|
|**OS**|Linux y Windows.|**Solo Linux**.|
|**Precio**|$$(Medio).|$$$ (Caro, x3 vs EBS).|
|**Uso Ideal**|Base de Datos, Disco de arranque (Root).|Servidor Web, WordPress compartido.|

## AMI

> De las siglas “Amazon Machine Image”, son las “ISO” del mundo de la nube.

- Están construidas para una region especifica (Y pueden ser copiadas a lo largo de las demás regiones.
- Se pueden lancar instancias desde AMI’s publicas proveidas por AWS, o una AMI propia que es hecha por ti mismo y mentenida por ti mismo.

Para crear un AMI lo que se suele hacer es; comenzar la instancia en EC2 y costumizarla, detener la instanacia, crear la AMI y finalmente lanzar las instancias desde otras AMI’s

## ELB & ASG

**ELB:**

ELB de sus siglas “Elastic Load Balancer”, se dedica a repartir el peso del trafico hacia tus instancias, sus características son:

- Tiene un **health checker** incluido (verifica si funciona la instancia).
- Existen 4 tipos de Load Balancers;
	- **Classic (CLB) -** El mas viejo.
	- **Application (ALB) -** Es el mas usado y esta dedicado al trabajo de la capa 7. Se usa en servicios como HTTP, HTTPS y Websocket
	- **Network (NLB) -** Para la capa 4, es el mas rápido de todos y se usa esencialmente en servicios como TCP, TLS y UDP.
	- **Gateway (GLB) -** Este es de capa 3 y es para el uso de software de 3ros principalmente, como firewalls, entre otros.

Dentro de los conceptos de ELB, existe uno llamado **sticky sessions**, esto quiere decir que

> ELB buscara que un cliente acceda a la misma instancia de forma continua por un tiempo determinado.

Esto para un manejo mas limpio de trafico. Lo logra por medio de una cookie que le da la indicación a ELB de cuanto tiempo debe de seguir accediendo a la misma pagina dicho cliente.

Ademas de ese concepto, existen otros dos mas que también son importantes, **cross zone** y **SSL/TLS;**

> **Cross-zone** es la capacidad de repartir la instancia de forma equivalente (es decir mas carga a las AZ con mas instancias y menor carga a las AZ con menos instancias) para evitar trafico lento.

**NOTA:** Para el **cross-zone** hay que pagar en casi todas los ELB, excepto en el de application **(ALB).**

> Y **SSL/TLS** es el cifrado del trafico entre la instancia y el cliente. (Similar a SSH)

Finalmente el concepto de **connection draining** (En los ELB tipo ALB y NLB se llama **deregistration delay**) es para explicar el delay que existe al terminar una instancia, esto lo maneja ELB para que cualquiera que este dentro de la pagina/app no tenga por terminada de forma instantánea su visita pero cualquiera que quiera entrar posterior a dar la señal no pueda pasar.

> Es un timer antes de dar como finalizada una instancia. Aun asi, si el timer se acaba, se corta la señal. (Es como poder correr al cliente latoso del final de turno cuando se acaba la tolerancia).

La tolerancia default es de 300 sec o 5 min

**ASG:**

Finalmente el concepto **ASG** es de **A**uto **S**caling **G**roup y hace referencia a un proceso de la nube encargado de crear o matar instancias dependiendo de la demanda.

Usa metricas para tomar las decisiones y estas metricas estan basadas en;

- **CPU usage**
- **Request**
- **Network in/out**
- **Custom**

Para crear nuevas instancias usa un template (molde) pre-fabricado y si nota que tu trafico es menor o mayor a lo estimado, crea o mata una instancia para dar el mejor rendimiento.

Sus disitintos tipos son:

- **Dynamic scaling:**
	- **Target Tracking** - Es mas simple, solo le das un tope.
	- **Simple / step tracking -** Ironicamente puede ser mas complejo porque es mas estricto, si baja de cierta metrica quita y si sube de cierta metrica mete, pero en la practica se hace bolas.
- **Scheduled scaling:**
    
	Te anticipas al trafico (como un black friday) y le dices en cierta hora sube a x instancias.
    
- **Predictive scaling:**
    
	Este es practicamente IA, dependiendo de tus habitos anade o quita estancias. Basado en tu historial (AWS hace el calculo por ti).
    

Existe un “cooldown” llamado **scaling cooldown** a la hora de crear instancias, para asi evitar aconglomerar las instancias. Viene por default en 300 seg.

Finalmente ELB puede comunicar a ASG que una instancia no sirve y ASG la mata y crea una nueva para ELB.

## RDS, Aurora & Elastic cache

### RDS

De sus siglas _“Relational Database Service”_ **es el servicio de base de datos en la nube** y como dice el nombre y siendo redundantes, son solo del tipo relacional, es decir, tipo SQL**.**

> Su principal uso es el de **crear un servicio de base de datos** al que pueden acceder tus apps hosteadas.

Y aunque bien podrías crear una instancia EC2 con tu data-base, las RDS nos aportan una variedad de beneficios, como lo son;

- OS patching automático.
- Backups manejadas por AWS
- Dashboards de tus daos.
- Multi AZ para recuperación de desastres.
- Upgrades manejadas por AWS
- Capacidad de escalado.
- Y Elastic Block Store (EBS).

Y aunque es un sin fin de beneficios, su contra principal es que;

> **No** puedes hacer **SSH.**

Tiene la capacidad de incrementar su tamaño de forma dinámica (Se configura el tope de tamaño).

Y tiene la función de **Read Replicas**, que no es nada mas que poder **crear copias asincrónicas de tu base de datos**, pero con la única finalidad de ser **de lectura,** así puedes dar **estas copias a cualquiera que necesite de los datos** mientras que usas **la master para la escritura.**

> Tiene otra función mas que es la **Multi AZ,** que son backups sincrónicos de emergencia.

Sus bases de datos permitidas son:

- PostgreSQL
- MySQL
- MariaDB
- Oracle
- Microsoft SQL server
- IBM data base
- Aurora (Este tendrá su propio apartado).

### Aurora

Aurora es un super RDS, su propiedad es de Amazon y es únicamente compatible con PostgreSQL y MySQL. La capacidad de crecimiento en la nube es enorme debido a su arquitectura.

Las cualidades que haces a Aurora LA base de datos para AWS son;

- Es 5 veces mas rápida que los RDS convencionales.
- Crece automáticamente, cuando tus datos crecen, aurora crece tu DB por ti.
- Tiene alta disponibilidad, cosa que entraremos mas en detalle mas adelante.
- Es muy eficiente.

Solo que todas estas virtudes claro que tienen un pero y ese es;

> Cuesta 20% mas que los RDS convencionales.

Ademas, aurora tiene una arquitectura especial, aurora crea 6 copias a lo largo de 3 AZ.

Este funciona como un contenedor inteligente en común. Cuando el master accede a escribir, accede a una de las 6 copias. Donde para guardar el contenido actual;

- 4 de las 6 copias tienen que dar el ok de actualizado para guard.
- cuando se accede a una copia solo se toman 3 de las 6 para leer.
- Si una de las 6 esta con data vieja, las otras 5 la corrigen y actualizan.

Esto es para hacer muy eficiente y anti-fallos al sistema, ya que tenemos solo guardando a 4 y accediendo solo a una de un grupo random de 3, es decir;

> Por probabilidad, es imposible que accedamos a la que no esta actualizada. Y como el peer to peer (actualización de las copias viejas) es ejecutado en segundo plano no se retrasa en actualizar las copias.


## Elastic Cache

Al igual que los RDS es un servicio de base de datos, pero en este caso es del tipo **no relacional** y es gestionado por dos tecnolog**í**as; **memcached** y **Redis.**

Elastic cache tiene una de las cualidades mas importantes, es almacenamiento en **RAM**.

> Y como es de esperarse es **muy r**á**pido (HP),** dado a que no intenta escribir la data en el disco todo el tiempo, solo almacena y proporciona los datos de forma constante.

Suele usarse para almacenar datos de forma temporal y que quieres que este disponible en todo momento.

- **Redis -** Remote directory service: Complejo y potente; entiende de listas, sets, mapas y sorted sets. Es persistente, es decir que al final intenta guardar los datos para poder continuar despues con los mismos.
	- **Alta disponibilidad.**
	- **Replicacion.**
- **Memcached -** Fuerza bruta pura, solo almacena texto, al apagar se pierde la data. Puede usar varios nucleos de CPU al mismo tiempo.
	- **Sharding (**Parte en varios pedazos la data, pero no tiene replicas).

Ahora la arquitectura que suele aplicarse para este tipo de bases de datos;

### Estrategias de Caché (Patterns)

Aquí es donde demuestras que sabes diseñar software. No basta con "poner un caché". Tienes que decidir **CÓMO** llenarlo. Hay dos estrategias principales:

### 1. Lazy Loading (Carga Perezosa) 🦥

Es la más común. Tu código (Python) hace todo el trabajo.

1. Tu App pregunta al ElastiCache: _"¿Tienes el dato del usuario 1?"_
2. **Cache Miss:** ElastiCache dice "No". ❌
3. Tu App va a RDS, lee el dato.
4. Tu App escribe el dato en ElastiCache para la próxima.
5. Tu App entrega el dato al usuario.

- **Ventaja:** Solo guardas lo que se usa. Ahorras memoria RAM.
- **Desventaja:** La primera vez es lenta (hace 3 viajes).
- **Problema: Stale Data** (Datos podridos). Si cambias el dato en RDS, el caché sigue teniendo el viejo hasta que caduque (TTL).

### 2. Write-Through (Escritura Directa) ✍️

Mantienes el caché siempre fresco.

1. Tu App quiere guardar un dato nuevo (Update/Insert).
2. Tu App escribe en RDS.
3. Tu App escribe **inmediatamente** el mismo dato en ElastiCache.

- **Ventaja:** El dato en caché nunca es viejo. Siempre está sincronizado.
- **Desventaja:** Escribes cosas que tal vez nadie lea nunca (desperdicio de RAM). Cada escritura es más lenta porque tienes que escribir en dos lugares.

## Route 53

Es el super DNS de la nube,


## S3




## Lambda


## Extras

## Tope de IOPs

Arriba de 256,000 IOPS = Instance Store.

Debajo de 256,000 IOPs = EFS’s

### AWS CloudShell

Si bien podemos usar las terminales de nuestros SO como CLI para AWS, hay una alternativa que optimiza tiempo de descarga, debugging e inclusive libra espacio de nuestro disco, esa opción es la terminal de la nube, se encuentra disponible solo en ciertas regiones del mundo y su principal función es la de suplir la terminal de escritorio que usamos.

### Puertos importantes

Alguno de los puertos mas usados son:

- 22 = SSH (Secure Shell) - Log into a Linux instance
- 21 = FTP (File Transfer Protocol) - Uploads files into a file share
- 22 = SFTP (Secure File Transfer Protocol) - Same but secure
- 80 = HTTP - Acces unsecured websites
- 443 = HTTPS - Acces secured websites
- 3389 = RDP (Remote Desktop Protocol) - Log into a Windows instance

**RDS Databases ports:**

- PostgreSQL: 5432
- MySQL: 3306
- Oracle RDS: 1521
- MSSQL Server: 1433
- MariaDB: 3306 (same as MySQL)
- Aurora: 5432 (if PostgreSQL compatible) or 3306 (if MySQL compatible)

### El buen amigo IAM

Nuestro servicio de IAM se encargara de crear un usuario en cualquier instancia para facilitarnos la conexión via SSH, este user tendrá el nombre de “ec2-user”.

### EC2 Instances prices compassion


  

---

Notas de estudio:

[[👤 IAM (Identity and Access Management)]]

[[🖧 EC2 (Elastic Compute Cloud)]]

[[🖧 EC2 Purchasing Options]]

[[🖧 EC2 Instance Store]]

[[🖧 Security Groups (Firewall)]]

[[🖧 EBS (Elastic Block Store)]]

[[🖧 EBS Snapshots]]

[[🖧 AMI (Amazon Machine Image)]]

[[🖧 EBS Volumes Types (Hard Drives)]]

[[🖧 EBS Encryption & Multi-Attach]]

[[🖧 EFS (Elastic File System)]]

[[🖧 EFS Performance & Modes]]

[[⚖️ ELB & ASG (High Availability)]]

[[🗃️ Amazon RDS (Relational Database Service)]]

[[🗃️ Amazon Aurora (High Performance)]]

[[🗃️ Amazon ElastiCache]]

[[Caching Patterns (Estrategias)]]

[[🧭 Amazon Route 53]]

[[🧭 Amazon Elastic Beanstalk]]

[[🪣 Amazon S3 buckets]]

[[🪣 S3 Storage Classes]]

[[🪣 S3 Express Zone]]

[[🌐 S3 Lifecycle Rules]]

[[🌐 S3 Event notification]]

[[🌐 S3 Baseline Performance]]

[[🌐 S3 Batch Operations]]

[[🌐 S3 Storage Lens]]

[[🔑 S3 Object Encryption]]

[[🔑 Amazon S3 CORS]]

[[🔑 S3 MFA Delete]]

[[🔑 S3 Access Logs]]

[[🔑 S3 Pre-signed URL’s]]

[[🔑 S3 Glacier Vault Lock]]

[[🔑 S3 Object Lock]]

[[🔑 S3 Access Points]]

[[🔑 S3 Object Lambda]]

[[🌎 AWS CloudFront]]

[[🌎 CloudFront ALB-EC2 Origin]]

[[🌎 CloudFront Geo Restriction]]

[[🌎 CloudFront Cache Invalidation]]

[[🌎 AWS Global Accelerator]]

[[💿 AWS Snowball]]

[[💿 FSX (File System “x”)]]

[[💿 Storage Gateway]]

[[💿 AWS Transfer Family]]

[[💿 AWS DataSync]]

[[⛓️‍💥 SQS (Simple Queue Service)]]

[[⛓️‍💥 SNS (Simple Notification Service)]]

[[⛓️‍💥 Kinesis Data Stream]]

[[⛓️‍💥 Data Firehose]]

[[⛓️‍💥 MQ]]

[[🧊 ECS (Elastic Container Service)]]

[[🧊 ECS extras]]

[[🧊 ECS architectures]]

[[🧊 ECR (Elastic Container Registry)]]

[[🧊 EKS (Elastic Kubernetes Service)]]

[[🧊 EKS extras]]

[[🧊 AWS App Runner]]

[[🧊 AWS App2Container (A2C)]]

[[⚡ AWS Lambda]]

[[⚡ Lambda extras]]

[[⚡ AWS DynamoDB]]

[[⚡ DynamoDB extras]]

[[⚡ API Gateway]]

[[⚡ AWS Steps Functions]]

[[⚡ Amazon Cognito]]

[[🗃️ DB Choosing part 1]]

[[🗃️ DB Choosing part 2]]

[[📉 Amazon Athena]]

[[📉 Amazon Redshift]]

[[📉 OpenSearch Service]]

[[📉 EMR (Elastic MapReduce)]]

[[📉 AWS Glue]]

[[📉 AWS Lake Formation]]

[[📉 Amazon Managed Service for Apache Flink]]

[[📉 MSK (Managed Streaming for Apache Kafka)]]

[[🤖 Amazon Rekognition]]

[[🤖 Amazon Transcribe]]

[[🤖 Amazon Polly]]

[[🤖 Amazon Lex & Connect]]

[[🤖 Amazon Comprehend]]

[[🤖 Amazon Comprehend Medical]]

[[🤖 Amazon SageMaker AI]]

[[🤖 Amazon Kendra]]

[[🤖 Amazon Personalize]]

[[🤖 Textract]]

[[👀 Amazon CloudWatch Metrics]]

[[👀 Amazon CloudWatch Logs]]

[[👀 Amazon CloudWatch Agents]]

[[👀 Amazon CloudWatch Alarms]]

[[👀 Amazon EventBridge]]

[[👀 Amazon CloudWatch Insights]]

[[👀 Amazon CloudTrail]]

[[👀 AWS Config]]

[[👤 AWS Organizations]]

[[👤 IAM - Advanced Policies]]

[[👤 IAM - Policy Evaluation Logic]]

[[👤 IAM Identity Center]]

[[👤 AWS Directory Services]]

[[👤 Control Tower]]

[[👤 IAM Access Analyzer]]

[[🛡️ KMS (Key Management Service)]]

[[🛡️ KMS Multi-Region keys]]

[[🛡️ S3 Replication Encryption]]

[[🛡️ Encrypted AMI Sharing Process]]

[[🛡️ SSM Parameter Store]]

[[🛡️ AWS Secrets Manager]]

[[🛡️ AWS Certificate Manager (ACM)]]

[[🔩 Amazon Pinpoint]]

[[🔩 AWS Instance Scheduler]]

[[🔩 AWS AppFlow (El puente hacia los SaaS)]]

[[🔑 S3 Object Encryption]]

[[🔑 S3 Object Lambda]]

[[🔑 S3 Object Lock]]

[[🔑 S3 Pre-signed URL’s]]

[[🪣 S3 Storage Classes]]

[[🛡️ Amazon GuardDuty]]

[[🚨 Migraciones de Datos a Gran Escala]]

[[🚨 AWS Backup]]

[[🚨 VMware Cloud on AWS]]

[[🚨 Migrando a Amazon Aurora]]

[[🚨 Disaster Recovery (DR) en AWS]]

[[🚨 AWS Elastic Disaster Recovery (DRS)]]

[[🌩️ VPC Peering]]

[[🌩️ NAT Gateway]]

[[🌩️ VPC Flow Logs]]

[[🌩️ VPC & CIDR Blocks]]

[[🌩️ Default VPC y Subnets]]

[[🌩️ Subnets, AZs y Ruteo]]

[[🌩️ VPC Traffic Mirroring]]

[[🌩️ Internet Gateway (IGW)]]

[[🌩️ AWS Direct Connect (DX)]]

[[🌩️ AWS Transit Gateway (TGW)]]

[[🌩️ NAT Instance (La reliquia)]]

[[🌩️ AWS Network Firewall & WAF]]

[[🌩️ Site-to-Site VPN & CloudHub]]

[[🌩️ Regional NAT Gateway (RNAT)]]

[[🌩️ VPC Endpoints (AWS PrivateLink)]]

[[🌩️ Bastion Hosts & Security Groups]]

[[🌩️ VPC FinOps & Data Transfer Costs]]

[[🌩️ IPv6 y Egress-Only Internet Gateway]]

[[🌩️ NACLs vs Security Groups & Ephemeral Ports]]

[[🔩 AWS Batch]]

[[📢 Fan Out Pattern]]

[[🚫 Blocking IP address]]

[[📩 Message Process]]

[[🔩 AWS Outposts]]

[[Caching Patterns (Estrategias)]]

[[💾 Caching Strategies]]

[[🛡️ AWS WAF (Web Application Firewall)]]

[[⚡ High Performance Computing]]

[[🛡️ AWS Macie]]

[[🔩 AWS Systems Manager (SSM) - Session Manager]]

[[🔩 AWS Systems Manager (SSM) - Gestión de Flotas]]

[[🛡️ Amazon Inspector]]

[[🔩 AWS Cost Explorer (El dashboard para FinOps)]]

[[🛡️ AWS Firewall Manager]]

[[🛡️ AWS CloudHSM (Hardware Security Module)]]

[[🛢️ S3 Storage Mechanism]]

[[🪝 Intercept API Calls]]

[[🚨 Servicios Híbridos y Migración (On-Premise a AWS)]]

[[🚨 AWS Database Migration Service (DMS)]]

[[🔩 AWS Cost Anomaly Detection]]

[[🔩 AWS Budgets]]

[[🛡️ Arquitectura Anti-DDoS en AWS]]

[[🔩 IAM PassRole con CloudFormation]]

[[🔩 Amazon SES (Simple Email Service)]]

[[🔔 S3 Event Notification (SQS, SNS, λ)]]

[[🛡️ AWS Shield (Protección DDoS)]]

[[🚀 Arquitectura para High Performance Computing (HPC)]]

[[🔩 AWS CloudFormation (El Terraform de AWS)]]

[[EC2 Instance High Availability]]



[[🗞️ AWS Well-Architected Framework]]

[[🗞️ Trusted Advisor]]

---
🔗 **Fuentes**
- [IAM JSON policy elements: Version](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_version.html)
- [AWS JSON policy elements: Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html)
- [Amazon EC2: Requires MFA (GetSessionToken) for specific EC2 operations](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_require-mfa.html)
- [Secure API access with MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/MFAProtectedAPI.html)
- [Require MFA authentication for IAM users that use the AWS CLI](https://repost.aws/knowledge-center/mfa-iam-user-aws-cli)
