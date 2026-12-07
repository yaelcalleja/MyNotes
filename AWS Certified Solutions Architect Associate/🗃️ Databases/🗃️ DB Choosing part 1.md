> 💡 Concepto: En el examen se pedirá que elijamos una base de datos, estos son los puntos a considerar a la hora de elegir.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Architecture based -** La respuesta para estas peguntas van a depender de que tipo de arquitectura manejes (lectura pesada, escritura pesada o carga de trabajo balanceada, etc).
	- [ ] **RDBMS -** RDS y aurora. Buenos para los joins, tipo SQL o para Online Transaction Processing.
	- [ ] **NoSQL databases -** DynamoDB (~JSON), ElasticCache (key/value pairs), Neptune (graphs), DocumentDB (for MongoDB), Keyspaces (for Apache Cassandra).
	- [ ] **Object Store -** S3 (for big objects) o Glacier (for backups / archives).
	- [ ] **Data Warehouse -** Redshift (OLAP), Athena y EMR
	- [ ] **Search -** OpenSearch (JSON) para texto libre y búsquedas no estructuradas.
	- [ ] **Graphs -** Amazon Neptune para desplegar relaciones entre la data.
	- [ ] **Ledger -** Amazon Quantum Ledger Database para una lista de transacciones. (Ojo: QLDB terminó su soporte el 31/07/2025; AWS recomienda migrar a Aurora PostgreSQL).
	- [ ] **Time Series -** Amazon Timestream

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas una DB que tenga un schema (Como se ve tu data, cual es su forma, etc) que evolucione rápidamente, entonces debemos pensar en DynamoDB
- Al hablar de DynamoDB si el examen dice que la carga puede pasar de unas pocas acciones 1000 por ejemplo a 1,000,000 de transacciones en menos de un minuto entonces provisioned mode **NO** es la mejor opción.

---
🔗 **Fuentes**
- [¿Qué es Amazon QLDB? (aviso de fin de soporte)](https://docs.aws.amazon.com/es_es/qldb/latest/developerguide/what-is.html)
