> 💡 Concepto: AWS pone todos los elementos para crear un modelo de Machine Learning, tú pones los cerebros que harán la magia.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **More Code - Less Infrastructure -** Normalmente para crear un modelo de ML tendrías que realizar todo el proceso de configuración e instalación de software y hardware en tu site para poder después ahora si realizar la lógica del modelado, con SageMaker está todo listo tu solo usas lo que ya está contruido.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.