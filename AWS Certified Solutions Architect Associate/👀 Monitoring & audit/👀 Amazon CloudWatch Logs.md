> 💡 Concepto: Un buen lugar para almacenar los logs de tu app dentro de la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Fastest logs storage -** CloudWatch es rápido para leer tus logs y el estado del servicio observado, por ello los logs se almacenan en grupos (carpetas) para identificarlos, luego en streams (contenido) que serán las log instances, log files específicos o contenedores que tienes para usar los logs. Pero es muy caro para almacenar mucha data por ello se puede implementar fechas de expiración para tus logs y no se te llene de logs viejos.
	- [ ] **Integration -** CloudWatch puede enviar los logs a; Amazon S3 (exports), Kinesis Data Stream, Kinesis Data Firehose, AWS Lambda, OpenSearch. Y todos los logs están encriptados por default.
	- [ ] **Sources -** Puede recibir los logs de; SDK, CloudWatch Logs Agent, CloudWatch Unified Agent, Elastic Beanstalk, ECS, AWS Lambda, VPC Flow Logs, API Gateway, CloudTrail based on filter y Route 53

☠️ La Trampa (Exam Hint):

- Como lo vimos en el apartado de la excepción, se pueden crear algunas métricas custom, sin embargo, es importante recalcar que AWS solo te brindará los básicos; uso de CPU, tráfico de red, lectura y escritura de discos, revisión de estado, etc. Pero por privacidad no te dará métricas que sean de datos delicados por ejemplo; Uso de memoria RAM, espacio libre en el disco duro, cantidad de usuarios logueados en tu app, etc. Esto es válido y se puede medir pero solo incluyéndolo con CloudWatch Agent, esa es la trampa, si te preguntan por métricas personalizadas, CloudWatch metrics no es suficiente.

---
🔗 **Fuentes**
- [Encrypt log data in CloudWatch Logs using AWS KMS](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html)
