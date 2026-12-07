> 💡 Concepto: A continuación se detalla los distintos tipos de bases de datos y sus características.

- 🔑 **Types (tipos)**
	- [ ] 🗄️ **RDS -** Maneja PostgreSQL, MySQL, Oracle, SQL Server, DB2, MariaDB, etc. Debes proporcionar el tamaño de la instancia RDS y el tamaño y tipo de EBS volume. Tiene capacidad de Auto-scaling para el almacenamiento, Read Replicas en Multi AZ, seguridad por medio de IAM, Security Groups, KMS y SSL en tráfico. tiene capacidad para backup automático de arriba de 35 días o DB Snapshots de forma manual, Manages and Scheduled maintenance (con downtime)
	- [ ] 🐬 **Aurora -** Es un API compatible con PostgreSQL / MySQL, en este servicio el storage y compute están separados, por parte del storage se almacena la data en 6 replicas a lo largo de 3 AZ, y por el lado del compute es dónde están las instancias de la base datos y es un cluster de DB a lo largo de multiples AZ, puedes usar custom endpoints para la lectura y escritura de tus instancias de DB. Seguridad, monitoreo y mantenimiento iguales a RDS. Existe una opción de Aurora Serverless para cargas de trabajo impredecibles, una de Aurora Global que te da arriba de 16 DB Read instances en cada región, una de Aurora Machine Learning para realizar ML con SageMaker y Comprehend y Aurora Database Cloning que es un nuevo cluster creado desde el ya existente que es más rápido que restaurar desde el Snapshot.
	- [ ] 🗃️ **ElastiCache -** Base de datos Redis / Memcached, ofrece cosas similares a RDS pero para caches, almacena data en la memoria RAM para reducir la latencia, usa una instancia del tipo ElastiCache, soporta clustering y multi AZ además de Read Replicas, misma seguridad de RDS más Redis Auth, mismas features de seguridad, monitoreo y mantenimiento de RDS. Para usarlo **se requiere de cambios en el código de la app para usarlo.**
	- [ ] 🔅 **DynamoDB -** Propiedad de AWS es un servicio de base de datos serverless NoSQL, con mili-segundos de latencia, tiene dos tipos de capacity modes; provisioned mode capacity con opción de auto scaling o on-demand capacity. Puede reemplazar a ElastiCache como almacenamiento de key / value, con alta disponibilidad, Multi AZ por default, las lecturas y escrituras están separadas por lo que se pueden tener distintos valores para cada una. DAX cluster para lecturas cache muy rápidas. Seguridad, autenticación y autorización por medio de IAM, procesamiento de eventos por medio DynamoDB Streams, tablas globales que permite replicas a lo largo de múltiples regiones. Backups automáticos arriba de 35 días con Point In Time Restore o on-demand backups, exportación/importación nativa hacia S3 y una evolución de schema muy rápida
	- [ ] 🪣 **S3 -** Es una base de datos del tipo key / value para objetos, es muy buena para **almacenar objetos grandes,** es además serverless, escala infinito, con un máximo de 50 TB para el objeto y con versionado. Permite versioning, encryption, replication, MFA-delete, Access logs. Tiene integración con SNS, SQS, Lambda, EventBridge.
	- [ ] 🍁 **DocumentDB -** La version de Aurora para mongoDB, se usa para almacenar, consultar e indexar JSON data, tiene los mismos beneficios de Aurora.
	- [ ] 🔱 **Neptune -** Una base de datos dedicada a los graphs, tiene replicas disponibles a lo largo de 3 AZ, con arriba de 15 read replicas, usado para apps que tengan datasets altamente conectados entre sí, almacena billones de relaciones y sus consultas son hechas en milisegundos. Existe una opción llamada Neptune Streams para poder reaccionar a ciertos eventos/cambios dentro de tus graphs en Neptune.
	- [ ] 👁️ **Keyspaces -** Una base de datos especializada para Apache Cassandra siendo esta una DB NoSQL, es serverless, escalable, alta disponibilidad, completamente manejado por AWS y escalará automáticamente tablas up/down basado en el tráfico a tu app, las tablas son replicadas en 3 AZ y usa el Cassandra Query Language, un solo dígito de milisegundo de latencia en cualquier escala, 1000s de request por segundo, con modos de capacidades iguales a DynamoDB (On-Demand o Provisioned
	- [ ] ⌛ **Timestream -** Una base de datos dedicada para time series, completamente manejada, rápida, escalable, serverless, escalado automático de la capacidad y puedes almacenar y analizar trillones de eventos por día. 1000s más rápido y con un costo de 1/10 en relación a una relational database,queries programadas, multi medidas records, SQL compatibility. Tiene un tearing para la data almacenada, la data reciente se queda en la memoria y la data histórica se almacena en un almacenamiento cost-optimized. Tiene funciones Built-in para la analítica de Time Series y encryption en tránsito y en reposo.

☠️ La Trampa (Exam Hint):

- En el examen quieren una base de datos que:
	- Guarde relational datasets o ejecute SQL queries, transactions - 🗄️ **RDS.**
	- Lo mismo que RDS pero con menos mantenimiento, más flexibilidad, mejor performance y más features - 🐬 **Aurora**
	- Que sea Key/Value store, tenga lecturas frecuentes, menos escritura, cache results for DB queries, guardado de session data para websites y que no use SQL - 🗃️ **ElastiCache.**
	- Nos ayude a crear una app serverless o cache serverless - 🔅 **DynamoDB**
	- Almacene datos estáticos, almacenamiento grande del tipo key/value o para Website Hosting - 🪣 **S3**
	- Trabaje con MongoDB - 🍁 **DocumentDB**
	- Almacene graphs - 🔱 **Neptune**
	- Almacene IoT devices info, time series data y tenga compatibilidad con Cassandra DB - 👁️ **Keyspaces**
	- Pueda tener una IoT app, facilite operational applications y real-time analytics - ⌛ **Timestream**

---
🔗 **Fuentes**
- [Uploading objects (tamaño máximo de objeto en S3)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html)
- [Using Amazon Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)
- [What Is Amazon Neptune?](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html)
- [Change data capture for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html)
