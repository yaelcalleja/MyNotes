> 💡 Concepto: Un servicio servrless para realizar Cron jobs para tus servicios de la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Triggers -** Con este servicio usaremos los triggers para realizar acciones (scripts). Ejemplo de triggers; La agenda de un Cron Job a cierta hora (schedule), Crear reglas de evento para reaccionar a servicios haciendo “x” cosa (Event Pattern) y llamar lambda functions, enviar mensajes SQS/SNS.
	- [ ] **Buses variant -** Es posible enviar nuestros triggers desde otros servicios como Zendesk, DataDog, etc por medio de un event bus que registra el evento y lo envía a nuestro EventBrige para reaccionar con nuestros scripts. Esto aplica con event bus por default para los servicios ya existentes de la nube, con partner event bus para los servicios anteriormente mencionados y con Custom Event bus para nuestras custom apps.
	- [ ] **Schema Registry -** EventBridge analiza los eventos en tu bus e infiere el esquema, el schema registry te permite generar código para tu aplicación que sabrá después como está estructurada tu data en el event bus

☠️ La Trampa (Exam Hint):

- **Composite Alarms -** Una de los usos comunes de las alarmas es crear alarmas sobre alarmas, es decir una alarma sobre otras alarmas ya existente que con OR y AND te ayuden a recibir las alarmas solo en situaciones específicas (ej; Si una alarma me dice alto consumo de CPU y alto consumo de red, no notificar, pero si me dice alto consumo de CPU y bajo consumo de red, notificar). Esto vendrá en el exámen.