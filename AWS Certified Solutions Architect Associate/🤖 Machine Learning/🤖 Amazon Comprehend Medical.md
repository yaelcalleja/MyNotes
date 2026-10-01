> 💡 Concepto: Un servicio de Machine Learning que detecta y retorna información útil en un texto clínico no estructurado.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Examples -** Resultados de estudios, notas del caso, las cuentas médicas, notas físicas, etc.
	- [ ] **PHI detector -** Usa NLP para detectar Protected Health Information (PHI) y facilita el uso de los mismos.
	- [ ] **Workflow -** Guardas tus documentos en Amazon S3, lo analísas en tiempo real con Kinesis Data Firehose o usas Amazon Transcribe para transcribir la conversación del paciente en texto que puede ser analizado por este servicio.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.