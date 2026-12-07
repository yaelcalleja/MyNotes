> 💡 Concepto: El servicio ETL (Extract, Transform and Load) serverless encargado de convertir, preparar y cargar tu data para lo que la necesites

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **ETL service -** Es un servicio que se encarga de extraer, transformar y cargar tu data para por ejemplo analíticas (aunque tienen muchos usos no solo para analíticas.).
	- [ ] **Parquet formater -** Una de las características importantes de glue es que puede darle formato parquet a tus archivos, haciendo esto facilitamos y optimizamos la lectura con athena.
	- [ ] **Glue Crawler / Glue Data Catalog -** Este es uno de los superpoderes de glue, el glue crawler es un robot encargado de leer un pequeña parte de tus datos almacenados, esto para crear por medio de IA un esquema de como están organizados tus datos. Esto se lo pasa a el glue data catalog que es el índice de tus datos en la biblioteca. Esto es importante porque athena trabaja con estos datos de una forma muy eficiente.
	- [ ] **Job Bookmarks -** Glue recuerda qué datos ya procesó para **no volver a procesar** lo viejo en la siguiente corrida.

☠️ La Trampa (Exam Hint):

- Si ves "Serverless ETL" o "Preparar datos para analítica", la respuesta es Glue al 100%.

---
🔗 **Fuentes**
- [Tracking processed data using job bookmarks](https://docs.aws.amazon.com/glue/latest/dg/monitor-continuations.html)
