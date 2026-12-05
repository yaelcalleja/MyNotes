> 💡 Concepto: Los distintos tipos de clases que puedes aplicar a los objetos dentro de los buckets en AWS y para que se usa cada uno de ellos.

- 📓 **Concepts**
	- [ ] 🧱 **Durabilidad**: Que tan poco probable es que Amazon S3 pierda un objeto (en un año).
        
		(En amazon S3 la durabilidad es del 99.999999999%, es decir que para que de un conjunto de 10,000,000 objetos, se pierda 1 pasarían en promedio 10,000 años antes).
        
	- [ ] **✅ Disponibilidad:** Que tan listo esta un servicio parara ser usado.
- 🔑 **Keywords**
	- [ ] **Standard - General Purpose:** Para información que se consulta constantemente, disponibilidad de 99.99% de baja latencia y capaz de manejar tráfico pesado. Guarda la data en mínimo 3 AZs y soporta la perdida de una AZ completa.
	- [ ] **Standard - Infrequent Access:** Para información que no se usa mucho pero que necesitas rápido, es más barato que standard GP y se usa por ejemplo para los backups. Disponibilidad del 99.9%. Tienen un tiempo mínimo de 30 días.
	- [ ] **One Zone - Infrequent Access:** Similar a infrequent access standard pero guardando la información en una sola AZ. Disponibilidad del 99.5%. La data se pierde si se destruye la AZ. Tiene un tiempo mínimo de 30 días.
	- [ ] **Glacier Instant Retrieval:** Es almacenamiento de costo bajo para guardar archivado o backups, en este caso es de consulta rápida (mili-segundos en la consulta) y la duración mínima para almacenar tus datos es de 90 días.
	- [ ] **Glacier Flexible Retrieval:** Es un almacenamiento que se divide en tres, expedited que te da tu data en un intervalo de 1 - 5 minutos, standard que te la regresa en 3 - 5 horas, bulk 5 - 12 horas y es GRATIS!. Como el anterior glacial, se tiene que tener por un mínimo de 90 días.
	- [ ] **Glacier Deep Archive:** Al igual que el resto de la serie glacier, sirve para data de larga duración, este en especifico es para archivos de mucha mas larga duración, tiene un retorno de la data en al rededor de 12 horas y necesita tener tu data como mínimo 180 días. En términos de costo, el mas barato en si.
	- [ ] **Intelligent Tiering:** Este es la joya de la corona, es prácticamente un almacenamiento inteligente, basado en el uso que se le da a la data, mueve los objetos entre sus propios tiers de acceso (frequent, infrequent, archive instant y opcionales archive / deep archive) para buscar el mas económico.

☠️ La Trampa (Exam Hint):

Intelligent tiering no es solo por buenas personas, AWS cobra una tarifa mensual por monitoreo de tus objetos.

---
🔗 **Fuentes**
- [Understanding and managing Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)
- [Data protection in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html)
- [Understanding archive retrieval options](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html)
- [Amazon S3 Storage Classes](https://aws.amazon.com/s3/storage-classes/)