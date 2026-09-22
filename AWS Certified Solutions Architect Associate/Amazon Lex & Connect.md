> 💡 Concepto: El equipo de ayuda para tu call center, Amazon Lex siendo un Automatic Speech Recognition para convertir voz a texto y entender la intención del mismo y Amazon Connect para recibir llamadas de teléfono, crear contact flows, cloud-based virtual contact center.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Lex -** Usa la misma tecnología que Alexa y ayuda mucho a crear chatbots y call center bots.
	- [ ] **Connect -** Se puede conectar con otros sistemas CRM o con AWS, es 80% más barato que los centros de soluciones tradicionales.
	- [ ] **Usual integrations -** Tenemos varias integraciones importantes: **Lambda Function** para invocar a una función, **HTTP** como un API común pero con los beneficios mencionados antes, **AWS Service** para exponer servicios de AWS.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.