> 💡 Concepto: Un servicio de Machine Learning completamente serverless y manejado por AWS diseñado para Natural Language Processing (NLP).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Relations searcher -** Usa modelos de Machine Learning para encontrar co-relaciones y relaciones en el texto (ex; Lenguaje del texto, extraer palabras claves, lugares, personas, entender que tan positivo o negativo es el texto, etc).
	- [ ] **Use cases -** Analizar la interacción con clientes (emails) para encontrar que es lo que deja una experiencia positiva o negativa. Crear y agrupar artículos por temas que Comprehend descrubrirá.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.