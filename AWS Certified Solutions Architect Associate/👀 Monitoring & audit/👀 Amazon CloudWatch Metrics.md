> 💡 Concepto: El supervisor de gastos de tus servicios de AWS, te brinda métricas de consumo sobre los servicios que usas en la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Metrics -** Provee de métricas para cada servicio de AWS siendo las métricas una variable a contabilizar, por ejemplo; Utilización de CPU, Networking, etc.
	- [ ] **Dimensions -** Una dimensión es un atributo de una métrica (ej; instance id, enviroment, etc.) y tenemos arriba de 30 dimensiones por métrica.
	- [ ] **The exception -** AWS te permite crear métricas custom, lo que significa que puedes crear métricas que quieras, pero que AWS no te brindará (como el consumo de RAM por ejemplo).
	- [ ] **Usual integrations -** Podemos crear un dashboard de nuestras métricas y podemos usar **CloudWatch metric** stream para enviar nuestras métricas directamente a Kinesis Data Firehose (o tambien software de terceros) para interactuar con nuestra data en casi tiempo real y con baja latencia.
	- [ ] **Resolución -** EC2 manda sus métricas cada **5 min** por default; con **Detailed Monitoring** (de paga) cada **1 min**. Las custom metrics pueden ser **high-resolution** (cada **1 segundo**).

☠️ La Trampa (Exam Hint):

- Como lo vimos en el apartado de la excepción, se pueden crear algunas métricas custom, sin embargo, es importante recalcar que AWS solo te brindará los básicos; uso de CPU, tráfico de red, lectura y escritura de discos, revisión de estado, etc. Pero por privacidad no te dará métricas que sean de datos delicados por ejemplo; Uso de memoria RAM, espacio libre en el disco duro, cantidad de usuarios logueados en tu app, etc. Esto es válido y se puede medir pero solo incluyéndolo con CloudWatch Agent, esa es la trampa, si te preguntan por métricas personalizadas, CloudWatch metrics no es suficiente.

---
🔗 **Fuentes**
- [Metrics concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html)
- [Manage detailed monitoring for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html)
- [Publish custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html)
