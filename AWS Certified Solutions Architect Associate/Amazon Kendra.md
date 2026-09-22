> 💡 Concepto: Servicio de búsqueda de documentos potenciado por Machine Learning .

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Extractor -** Permite extraer preguntas directamente del contenido de los documentos
	- [ ] **Benefits -** Natural language search capabilities, aprendizaje de las interacciones/feedback del usuario para regresar resultados preferidos y capacidad de manualmente realizar ajustes muy precisos para algunos resultados de búsqueda.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.