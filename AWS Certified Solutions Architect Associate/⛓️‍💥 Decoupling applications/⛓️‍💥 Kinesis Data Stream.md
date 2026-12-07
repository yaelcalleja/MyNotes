> 💡 Concepto: Tu recolector y almacenista de datos en tiempo real.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Real Time Data -** Cualquier suceso que está sucediendo en el momento, por ejemplo:
		- Dispositivos IoT.
		- Clicks específicos.
		- Logs y métricas sucediendo en el momento.
	- [ ] **Queue On-Live -** Esta herramienta almacena dichas interacciones por parte del “producer” en tiempo real y se las pasa a cualquier “consumer” que sea responsable de atender dicha interacción.
	- [ ] **Shard Condition -** Para poder usar Kinesis, usamos lo que es un “shard”, es decir un bloque de información que puede u obtener 1000 records por segudo (1MB/s) o sacar 2000 records por segundo (2MB/s). Y claro que se paga por shard provisionado por hora ajustando **manualmente** la cantidad de shards.
	- [ ] **On-demand -** Si queremos pagar solo por lo que usamos existe esta opción que nos permite una capacidad de 4000 records por segundo (4 MB/s) y pagas por stream, por hora y por salida y entrada de data por GB
	- [ ] **Partition Key -** Decide a qué shard cae cada record; el **orden se garantiza dentro de un shard** (ej. usa el ID del sensor como partition key para mantener sus datos en orden).
	- [ ] **Enhanced Fan-Out -** Cada consumer recibe su propio **2 MB/s por shard** (dedicado) en vez de compartirlo con los demás consumers.

☠️ La Trampa (Exam Hint):

- Este servicio tiene que venir a tu mente en cuanto escuches en el examen “información en tiempo real”.
- La data se retiene desde que se subió hasta 365 días, tiene la capacidad para “re-procesar” la data por los consumers, no puedes borrar la data de Kinesis hasta que expire, hasta 10 MiB de data, la data se ordena garantizando el mismo “Partition Key” (mismo key → mismo shard → mismo orden)

---
🔗 **Fuentes**
- [Quotas and limits (Kinesis Data Streams)](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html)
- [Amazon Kinesis Data Streams terminology and concepts](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html)
- [Choose the right mode to stream in](https://docs.aws.amazon.com/streams/latest/dev/how-do-i-size-a-stream.html)
- [Develop enhanced fan-out consumers with dedicated throughput](https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html)
