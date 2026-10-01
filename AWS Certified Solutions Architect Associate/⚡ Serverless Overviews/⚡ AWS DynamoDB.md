> 💡 Concepto: Base de datos no relacional de alto rendimiento nativa de amazon y con capacidad de servir sin necesidad de un servidor o instancia (Serverless).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Really high performance -** Con alta disponibilidad, escalado masivo, millones de request por segundo, trillones de campos y 100s de TB en almacenamiento.
	- [ ] **Low cost -** Al no tener que mantener infraestructura es de bajo costo sin necesidad de mantenimiento o parches, con las opciones de Standard e Infrequent Access para reducir aún más el costo.
	- [ ] **Tables Data Base -** Dynamo está hecho de tablas pero no tienes que crear la DB, ya existe, cada tabla tiene una Primary Key y cada tabla puede tener un número infinito de rows y cada row tiene atributos y un peso máximo de 400 KB por row.
	- [ ] **Data type -** Para este tipo de servicio en específico, se pueden usar datos tales como; Scalar (String, Number, Binary, etc), Document Type (List, Map), Set Type (String set, Number Set, Binary Set)
	- [ ] **Provisioned Mode -** Tu configuras que tanta capacidad de leer y escribir esperas por segundo y pagas por cada capacidad de lectura y escritura.
	- [ ] **On-demand Mode -** Pagas por el uso sin necesidad de adivinar cuantos recursos necesitas, sin embargo por lo mismo es más caro aunque funciona mejor con cargas impredecibles de trabajo.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.