> 💡 Concepto: Un diagrama de flujo visual para orquestar tus funciones Lambda en AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Visual helper -** Nos permite visualizar el workflow de nuestras funciones de forma fácil e interactiva.
	- [ ] **Benefits -** Sequence, parallel, conditions, timeouts, error handling.
	- [ ] **Usual integrations -** EC2, ECS, On-premises servers, API gateway, SQS queues, etc.
	- [ ] **Standard vs Express -** **Standard**: hasta **1 año**, exactly-once (pagos, procesos largos). **Express**: hasta **5 minutos**, alto volumen (IoT, eventos), at-least-once o at-most-once.

☠️ La Trampa (Exam Hint):

- Si necesitamos un servicio que nos facilite visualizar workflows y manipularlos, esta es una muy buena opción.

---
🔗 **Fuentes**
- [Choosing workflow type in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html)
