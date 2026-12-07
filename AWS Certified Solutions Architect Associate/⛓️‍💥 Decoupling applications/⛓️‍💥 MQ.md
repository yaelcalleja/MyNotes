> 💡 Concepto: Es un servicio de "Message Broker" administrado para **Apache ActiveMQ** y **RabbitMQ**. Básicamente, AWS te renta el servidor de mensajería tradicional que ya usabas en tu oficina, pero ellos lo mantienen prendido.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Lift and Shift -** Sirve para tomar una aplicación vieja de tu centro de datos y subirla a la nube tal cual, sin cambiarle una sola línea de código a su sistema de mensajería.
	- [ ] **Standard Protocols -** SQS solo habla "idioma AWS" (su propia API). Amazon MQ habla los lenguajes universales de la industria: **AMQP, MQTT, STOMP y WebSockets**.
	- [ ] **No "Serverless" -** A diferencia de SQS que escala infinitamente sin que te des cuenta, en Amazon MQ sí tienes que elegir el tamaño del servidor (ej. `mq.m5.large`) y decirle explícitamente a AWS que quieres configurarlo en **Multi-AZ** para que no se caiga.

☠️ La Trampa (Exam Hint):

La ÚNICA vez que vas a elegir Amazon MQ como respuesta correcta, es si el problema dice textualmente alguna de estas dos frases:

1. _"La empresa usa actualmente protocolos estándar de la industria como MQTT o AMQP."_
2. _"El tiempo de migración es corto y la empresa **no quiere / no puede reescribir el código** de su aplicación existente."_

---
🔗 **Fuentes**
- [What is Amazon MQ?](https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/welcome.html)
- [Using Amazon MQ for ActiveMQ](https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/working-with-activemq.html)
