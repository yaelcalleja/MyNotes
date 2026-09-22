> 💡 Concepto: Un servicio de Machine Learning para crear apps con recomendaciones personalizadas en tiempo real.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Amazon Like -** Usa la misma tecnología que usa amazon compras para recomendarte artículos de tu interés basado en sus recientes compras, búsquedas, etc.
	- [ ] **Fast implementation -** Te permite implementar dichas funciones en cuestión de días, sin necesidad de construir, entrenar y desplegar ML solutions.
	- [ ] **Util integrations -** Integraciones directas con SMS, email marketing, apps, etc.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.