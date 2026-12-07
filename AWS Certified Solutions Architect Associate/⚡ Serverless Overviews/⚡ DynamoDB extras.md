- 🔑 **Keywords (Gatillos)**
	- [ ] **Dynamo DB Accelerator (DAX) -** La memoria caché de DynamoDB, funciona igual que elastic cache pero creada para optimizar Dynamo para operaciones con mucha rapidez (Como videojuegos y transacciones bancarias) y sin necesidad de modificar el código. simplemente le dices a tu código de Python o Node.js que apunte al "Endpoint de DAX" en lugar del de DynamoDB.
	- [ ] **Dynamo Streams -** Permite realizar un procesamiento en el momento de los datos que le llegan (Sin tener que esperar a todo un lote de data para procesar) y nos ayuda a realizar varias operaciones en tiempo real (invocar funciones lambda, envío de correos por cliente nuevo en la db, etc).
		- 24 horas de retención de la data.
		- Número limitado de “consumers”.
		- Procesamiento usando AWS Lambda Trigger o DynamoDB Stream Kinesis adapter.
	- [ ] **Dynamo Global Table -** Son replicas que se reparten a lo largo del mundo para tener poca latencia con DynamoDB (Como CloudFront).
	- [ ] **TTL -** Time To Live, es una fecha de expiración para la data en tu DB, tu decides si colocarla y su duración (En el examen se usa mucho con el manejo de web session).
	- [ ] **Dynamo for Backups -** Con esta herramienta también puedes realizar tus backups. Tienes dos opciones, continuous backup using point-in-time recovery, dónde cada recovery crea una nueva tabla y se usan los últimos 35 días para tu backup o On-demand backups dónde se puede hacer un backup entero y retenerlo hasta que tu lo borres.
	- [ ] **S3 integration -** Dynamo también tiene la capacidad de exportar tus tablas a S3 o de importar desde S3 cualquier archivo del tipo CSV, DynamoDB JSON o ION

---
🔗 **Fuentes**
- [Change data capture for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html)
