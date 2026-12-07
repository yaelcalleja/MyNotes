> 💡 Concepto: Un buen lugar para almacenar los logs de tu app dentro de la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Fastest logs storage -** CloudWatch es rápido para leer tus logs y el estado del servicio observado, por ello los logs se almacenan en grupos (carpetas) para identificarlos, luego en streams (contenido) que serán las log instances, log files específicos o contenedores que tienes para usar los logs. Pero es muy caro para almacenar mucha data por ello se puede implementar fechas de expiración para tus logs y no se te llene de logs viejos.
	- [ ] **Integration -** CloudWatch puede enviar los logs a; Amazon S3 (exports), Kinesis Data Stream, Kinesis Data Firehose, AWS Lambda, OpenSearch. Y todos los logs están encriptados por default.
	- [ ] **Sources -** Puede recibir los logs de; SDK, CloudWatch Logs Agent, CloudWatch Unified Agent, Elastic Beanstalk, ECS, AWS Lambda, VPC Flow Logs, API Gateway, CloudTrail based on filter y Route 53

☠️ La Trampa (Exam Hint):

- **Export a S3 ≠ tiempo real -** El export a S3 puede tardar **hasta 12 horas**. Si piden mandar los logs en (casi) tiempo real → **Subscription Filter** hacia Kinesis Data Streams, Firehose o Lambda (también entre cuentas).
- **Alarmas sobre logs -** "Avísame cuando aparezca `ERROR` 5 veces" → **Metric Filter** (convierte el log en métrica) + CloudWatch Alarm. Ojo: no aplica a logs viejos.
- **Retención -** Por default los logs se guardan **para siempre**; si quieres ahorrar, ponle retención al log group.

---
🔗 **Fuentes**
- [Encrypt log data in CloudWatch Logs using AWS KMS](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html)
- [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html)
- [Exporting log data to Amazon S3](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/S3Export.html)
- [Real-time processing of log data with subscriptions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions.html)
- [Creating metrics from log events using filters](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/MonitoringLogData.html)
