> 💡 Concepto: Los distintos métodos usados para encriptar la data dentro de tus buckets en amazon S3.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Server-Side Encryption (SSE):**
		- **SSE-S3**: Es el servicio de encriptación por default para los buckets y usa llaves manejadas y pertenecientes a AWS. Su sistema de encriptado es AES-256 y se debe establecer el header “x-amz-server-side-encryption”:”AES256”
		- **SSE-KMS:** De las siglas Key Management Service es este el que se encarga de cuidar las key de tu cifrado. Necesitamos tener el header “x-amz-server-side-encryption”:”aws:kms” activo para usarlo, sus ventajas es que el usuario tiene más control y se puede auditar el uso de las key con Cloud Trail.
		- **SSE-C:** Cuando tu mismo manejas tus llaves de encriptación. S3 usa las llaves pero las descarta tras su uso y necesita que la key sea incluida para cada petición HTTP. Cuando se usa este modelo de encriptado el endpoint HTTPS es obligatorio. Desde abril 2026 SSE-C viene **deshabilitado por default** en buckets nuevos; hay que habilitarlo a mano con `PutBucketEncryption`.
		- **DSSE-KMS:** Dual-layer, igual que SSE-KMS pero con dos capas de cifrado (para compliance). No soporta S3 Bucket Keys.
	- [ ] **Client-Side Encryption:** Busca encriptar el archivo antes de ser subido a tu bucket
	- [ ] **Encryption in transit (SSL/TLS)**: Quiere decir que la conexión entre tu cliente y el servidor está encriptada (HTTPS), se activa haciendo una bucket policy indicando que se niega cualquier acción (`s3:*`) si la condición es la siguente: “aws:SecureTransport”:”false”

☠️ La Trampa (Exam Hint):

- Una desventaja que tiene SSE-KMS es que para poder cifrar, obtener llaves y descifrar una vez más necesita llamar a una API y al hacerlo gasta request de tu cuota de request por segundo, eso significa que si tu bucket tiene mucho trafico puede que no sea el que más te convenga.
- Para solucionar el problema de cuotas y costos de KMS en S3, AWS introdujo los **S3 Bucket Keys;**
	- En lugar de que S3 llame a KMS por _cada_ archivo que descargas, S3 genera una llave temporal a nivel del bucket que dura un rato. Esto reduce las llamadas a KMS (y los costos) en un **99%**..
- Ademas, es posible crear una policy para que tus buckets tengan si o si un tipo de encriptado (Por ejemplo que solo se pueda subir objetos con KMS encryption), estas policies son consideradas antes de tu configuracion por default de encriptacion.

---
🔗 **Fuentes**
- [Protecting data with encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html)
- [Using server-side encryption with Amazon S3 managed keys (SSE-S3)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html)
- [Using server-side encryption with AWS KMS keys (SSE-KMS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html)
- [Using dual-layer server-side encryption with AWS KMS keys (DSSE-KMS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingDSSEncryption.html)
- [Using server-side encryption with customer-provided keys (SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html)
- [Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html)
- [AWS KMS Request quotas](https://docs.aws.amazon.com/kms/latest/developerguide/requests-per-second.html)
- [Examples of Amazon S3 bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html)
