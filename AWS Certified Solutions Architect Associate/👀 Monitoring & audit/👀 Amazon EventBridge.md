> 💡 Concepto: Un servicio servrless para realizar Cron jobs para tus servicios de la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Triggers -** Con este servicio usaremos los triggers para realizar acciones (scripts). Ejemplo de triggers; La agenda de un Cron Job a cierta hora (schedule), Crear reglas de evento para reaccionar a servicios haciendo “x” cosa (Event Pattern) y llamar lambda functions, enviar mensajes SQS/SNS.
	- [ ] **Buses variant -** Es posible enviar nuestros triggers desde otros servicios como Zendesk, DataDog, etc por medio de un event bus que registra el evento y lo envía a nuestro EventBrige para reaccionar con nuestros scripts. Esto aplica con event bus por default para los servicios ya existentes de la nube, con partner event bus para los servicios anteriormente mencionados y con Custom Event bus para nuestras custom apps.
	- [ ] **Schema Registry -** EventBridge analiza los eventos en tu bus e infiere el esquema, el schema registry te permite generar código para tu aplicación que sabrá después como está estructurada tu data en el event bus

☠️ La Trampa (Exam Hint):

- **Reaccionar a una API call -** "Avísame cuando alguien borre un Security Group / haga login como root" → regla de **EventBridge** sobre los eventos "AWS API Call via CloudTrail" (necesitas un trail activo) → SNS o Lambda.
- **Eventos entre cuentas -** Mandas eventos al **event bus de otra cuenta**, y esa cuenta lo permite con una **resource-based policy** en su bus.
- **Archive & Replay -** Guardas eventos en un archive y los puedes **volver a reproducir** (solo hacia el bus de origen), útil para reprocesar después de arreglar un bug.

---
🔗 **Fuentes**
- [AWS service events delivered via AWS CloudTrail](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html)
- [Sending and receiving events between AWS accounts in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html)
- [Archiving and replaying events in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html)
