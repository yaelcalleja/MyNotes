> 💡 Concepto: Es un servicio de entrega (ingesta) de datos masivos. Su único trabajo es atrapar miles de registros de datos por segundo, agruparlos en "paquetes" (batching) y arrojarlos a un destino final de almacenamiento o análisis.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Delivery Boy -** A diferencia de las colas o las bases de datos, Firehose **no guarda datos**. Los atrapa, los empaqueta y los entrega inmediatamente. Si el destino no está listo, lo reintenta, pero no es un lugar de almacenamiento.
	- [ ] **Batching -** No manda los datos de uno por uno. Se espera a juntar cierta cantidad de megabytes (ej. 1 MB) o a que pase cierto tiempo (ej. 60 segundos) y manda todo el bloque junto.
	- [ ] **On-the-fly Transformation -** Antes de entregar la data, Firehose puede llamar a una función **Lambda** para transformar el archivo (por ejemplo, convertir un archivo CSV a JSON, o quitar contraseñas de un log) y luego guardar el archivo ya limpio.
	- [ ] **The Big 4 Destinations -** Solo puede entregar datos de forma nativa a 4 destinos principales de AWS: **Amazon S3, Amazon Redshift** (Data Warehouse), **Amazon OpenSearch** (para buscar en logs) y proveedores de terceros como Datadog o Splunk (también HTTP endpoints propios y tablas Apache Iceberg).

☠️ La Trampa (Exam Hint):

- Si la pregunta dice que necesitas **"Tiempo Casi Real (Near Real-Time / ~60 segundos)"**, que no quieres administrar servidores (Fully Managed), y que el objetivo final es **guardar los datos en S3 o Redshift** → La respuesta automática es **Amazon Firehose**.
- Una trampa clásica es cómo optimizar costos en S3 cuando guardas logs. Firehose tiene una casilla mágica que te permite convertir archivos de texto normales (JSON/CSV) a formatos comprimidos de columnas como **Parquet** u **ORC** antes de guardarlos en S3. Esto hace que Amazon Athena lea los datos 10 veces más rápido y te cueste una fracción del precio.

---
🔗 **Fuentes**
- [Configure destination settings](https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html)
- [Amazon Data Firehose FAQs](https://aws.amazon.com/firehose/faqs/)
