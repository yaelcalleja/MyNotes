> 💡 Concepto: Cómo se comporta la encriptación cuando replicas objetos de un bucket a otro (CRR/SRR): qué se copia solo y qué necesita que lo actives tú.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Cross-Region / Same-Region (CRR y SRR)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Replicated by default -** Objetos sin encriptar, **SSE-S3** y **SSE-C** se replican sin configurar nada extra (los métodos están en [[🔑 S3 Object Encryption]]).
	- [ ] **SSE-KMS opt-in -** Los objetos con **SSE-KMS / DSSE-KMS NO se replican por default**. Hay que activarlo en la regla (`SseKmsEncryptedObjects`) y decirle qué KMS key usar en el destino (`ReplicaKmsKeyID`), que tiene que vivir en la misma región que el bucket destino.
	- [ ] **IAM role + KMS permissions -** El role de replicación necesita `kms:Decrypt` sobre la key de origen y `kms:Encrypt` sobre la key de destino (más la key policy que lo permita).
	- [ ] **Same type as source -** Si el objeto viene con SSE-S3 o SSE-KMS, la réplica conserva ese tipo de encriptación; el default encryption del bucket destino solo se aplica a los objetos que llegan sin encriptar.
	- [ ] **Multi-Region keys -** Con [[🛡️ KMS Multi-Region keys]] puedes activar *Multi-Region key resolution* y S3 re-encripta la réplica con la key "hermana" de la región destino, sin tener que especificar una key de destino por cada una.

☠️ La Trampa (Exam Hint):

- **"Configuré CRR y los objetos encriptados con KMS no aparecen en el destino" →** Falta el opt-in de SSE-KMS en la regla + la KMS key de destino + `kms:Decrypt`/`kms:Encrypt` en el role. Versioning y el role ya no son el problema si los objetos sin encriptar sí llegan.
- **Cross-account con SSE-KMS →** Tiene que ser una **customer managed key**: las AWS managed keys (`aws/s3`) no se pueden usar entre cuentas, así que no sirven para replicar a otra cuenta.
- **Muchos objetos KMS + CRR = 503 (throttling) →** Cada réplica gasta llamadas a KMS; si te pegas con la cuota, pides aumento en Service Quotas.

---
🔗 **Fuentes**
- [Replicating encrypted objects (SSE-S3, SSE-KMS, DSSE-KMS, SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html)
- [What does Amazon S3 replicate?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html)
