> 💡 Concepto: Son espacios de memoria donde se alojan tus cosas en la nube, eso quiere decir que si subes algo a AWS, ese algo se guarda en buckets en forma de “objetos”.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Namespace Global
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Standard static website container** - Se usan mucho para las paginas web estáticas
	- [ ] **Policies dependent** - Cuando queremos permitir el trafico a nuestro bucket, necesitamos policies que lo protejan.
	- [ ] **Asynchronous replicas** - Se puede copiar un contenido de un contenedor a otro de forma a-sincrónica, de manera que el otro contenedor recibirá los objetos del primero.
	- [ ] **Versioning -** Se tiene que activar al nivel del bucket y nos permite actualizar archivos dentro del bucket y al mismo tiempo mantener la version anterior de ese mismo archivo.
	- [ ] **Unique names** - Cada bucket debe tener un nombre único a lo largo de todo el mundo.
	- [ ] **Buckets capacity** - Infinita. Tamaño máximo por objeto : **50 TB** (antes 5 TB, cambió en dic 2025).
	- [ ] **Block Public Access -** Viene **activado por default** en los buckets nuevos y **le gana** a cualquier bucket policy o ACL que intente hacer algo público. Se configura a nivel organización, cuenta, bucket o access point. (Si tu sitio web estático no carga → revisa esto).
	- [ ] **Strong consistency -** Después de un PUT o DELETE, la siguiente lectura ya ve el cambio (**strong read-after-write consistency**), sin costo extra.

☠️ La Trampa (Exam Hint):

- **Extras de las Asynchronous Replicas:**
    
	Para usarlos debe activarse en versionado en ambos buckets y no esta permitido el chained replicas, si copias de de bucket 1 a bucket 2 y bucket 2 tiene regla a un 3er bucket, las réplicas que llegaron del bucket 1 NO pasan al 3ro (solo con Batch Replication).
    
	- **CRR**: Cross Region Replicas
	- **SRR**: Same Region Replicas

---
🔗 **Fuentes**
- [Amazon S3 increases the maximum object size to 50 TB](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-maximum-object-size-50-tb)
- [General purpose bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html)
- [Requirements and considerations for replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html)
- [What does Amazon S3 replicate?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html)
- [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [What is Amazon S3? (data consistency model)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html#ConsistencyModel)
