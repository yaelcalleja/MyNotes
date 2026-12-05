> 💡 Concepto: Lo que hace es hacer la chamba de reconocer eventos dentro de tu bucket y poder pasarlo a cualquier feature de Amazon

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Events:** Pueden ser como creación, movimientos, eliminación y restauración de los objetos
	- [ ] **Name filtering:** Permite filtrar entre los distintos objetos usando sufijos (suffix) y prefijos (prefix)
	- [ ] **Random delivery:** Suele ser rápido en generar el evento y entregarlo (segundos) pero puede tardar minutos.
	- [ ] **Event targets:** SQS, Lambda y SNS
	- [ ] **Amazon event bridges:** Si lo activas en el bucket, todos los eventos terminan aquí y posteriormente al crearle reglas se pueden distribuir los eventos a 18 servicios distintos de AWS.

☠️ La Trampa (Exam Hint):

**IAM Permissions:** No usamos IAM roles, en su lugar usamos resources access policies para que otros features puedan acceder a esa data de eventos.

---
🔗 **Fuentes**
- [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html)
- [Event notification types and destinations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html)
- [Using EventBridge](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html)
- [Amazon S3 Event Notifications with Amazon EventBridge help you build advanced serverless applications faster](https://aws.amazon.com/about-aws/whats-new/2021/11/amazon-s3-event-notifications-amazon-eventbridge-build-advanced-serverless-applications/)
- [Granting permissions to publish event notification messages to a destination](https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html)
