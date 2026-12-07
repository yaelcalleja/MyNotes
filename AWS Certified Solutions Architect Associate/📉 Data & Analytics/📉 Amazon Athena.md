> 💡 Concepto: El aliado serverless de tus bucket S3 para analizar la data almacenada usando lenguaje SQL para las queries.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **File type support -** CSV, JSON, ORC, Avro y Parquet
	- [ ] **Federated query -** Si bien athena suele usarse en S3 para realizar queries, athena es más que solo un servicio de consulta S3, puede realizar esas consultas en bases de datos relacionales, no relacionales, objetos y tus propias fuentes de data (Como la data almacenada en el site).
	- [ ] **Data Source Connectors -** Estos connectors corren en Lambda para poder ejecutar Federated Queries a los distintos servicios que almacenan tu data. Además puede guardar el resultado de regreso en un bucket S3.

☠️ La Trampa (Exam Hint):

- Si necesitamos analizar data en S3 de forma serverless usando queries SQL serverless, athena tiene que ser nuestro principal pensamiento.
- **Performance improvement -** Amazon nos cobrará 5 USD por TB de data escaneada, por lo que necesitaremos implementar medidas para reducir el costo por lote de data, para ello; Usaremos un data type llamado **columnar data** que suele usarse Apache Parquet o ORC y podemos usar Glue para convertir nuestra data en ese formato, comprimir la data para conseguir consultas más pequeñas, particionar tus datasets por medio de slashes en la ruta al objeto en S3 para facilitar tus queries y finalmente tener archivos grandes en lugar de muchos pequeños

---
🔗 **Fuentes**
- [Amazon Athena Pricing](https://aws.amazon.com/athena/pricing/)
