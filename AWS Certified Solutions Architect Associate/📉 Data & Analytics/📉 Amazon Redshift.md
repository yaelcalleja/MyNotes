> 💡 Concepto: Motor de búsqueda basado en PostgreSQL hecho para OLAP (Online Analytical Processing), es decir está hecho para procesamiento pesado de data, hablamos de petabytes de data.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **High performance -** Es 10 veces más rápido que otros data warehouses, escala PBs de data.
	- [ ] **Columnar storage -** Almacena la data en columnas en lugar del tradicional row model.
	- [ ] **Bi-modes -** Para usarlo necesitaremos especificar el modo, ya sea provisioned cluster o Serverless cluster.
	- [ ] **Athena differences -** Es más rápido en queries, joins y agregaciones debido a su almacenamiento columnar y procesamiento en paralelo (Redshift **no** usa indexes), pero necesita de un cluster completo para su uso a diferencias del servicio serverless de Athena.
	- [ ] **Heavy weight -** Cuando hablamos de Redshift no pensamos en consultas simples, es un peso pesado para la data analytics.
	- [ ] **Redshift Spectrum -** Es una conexión con S3 para esa data que no quieres cargar en los discos duros de Redshift, te permite leer la data directamente de S3

☠️ La Trampa (Exam Hint):

- **Cargar mucha data -** "Meter millones de registros desde S3 a Redshift de la forma más eficiente" → comando **COPY** (carga en paralelo desde S3, EMR, DynamoDB), **no** INSERTs uno por uno.

---
🔗 **Fuentes**
- [Unsupported PostgreSQL features (Redshift)](https://docs.aws.amazon.com/redshift/latest/dg/c_unsupported-postgresql-features.html)
- [Amazon Redshift and PostgreSQL](https://docs.aws.amazon.com/redshift/latest/dg/c_redshift-and-postgres-sql.html)
- [Use a COPY command to load data](https://docs.aws.amazon.com/redshift/latest/dg/c_best-practices-use-copy.html)
