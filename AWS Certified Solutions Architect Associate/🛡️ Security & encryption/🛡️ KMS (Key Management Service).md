> 💡 Concepto: AWS cuida tus claves de encryption, tu solo usas los recursos.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Capabilities -** Al ser un servicio de AWS tiene integración nativa con IAM, auditorias con CloudTrail e integración nativa a la mayoría de servicios de AWS (EBS, S3, RDS, etc).
	- [ ] **Flavors -** Aquí detallamos los dos tipos de encriptación:
		- **Symmetric (AES-256 keys):** Una única key que encripta y desencripta tus objetos de AWS, nunca tiene acceso al KMS key desencriptado (Se necesita llamar a KMS API para usarla).
		- **Asymmetric (RSA y ECC key pairs):** Se tiene un par de keys una pública (la que encripta la data) y otra privada (que desencripta la data). Se tiene acceso la key publica (descargándola) pero nunca a la privada.
	- [ ] **Distributions -** Ahora detallamos los tipos de KMS key existentes:
		- **AWS Owned Keys**: Son gratuitas, son las que están por default y entre ellas se encuentran las: SSE-S3, SSE-SQS, SSE-DDB (Existen pero tu nunca las manejas).
		- **AWS Managed Keys**: Son gratuitas pero solo puedes usarla con el servicio que está asociada, suele empezar con aws/ y después el service (ej: aws/rds).
		- **Keys propias creadas en KMS**: 1$ per month
		- **Keys propias importadas**: 1$ per month + ($0.03 / 10,000 calls) por llamada a la API (este cobro por llamadas aplica a todas las keys, no solo a las importadas)
	- [ ] **Distributions V2 -** Y finalmente las Automatic Key rotation:
		- **AWS-managed KMS key**: Rota automáticamente cada año.
		- **Customer-managed KMS key:** Se debe de habilitar es automática (cada 90 a 2560 días, default 365) y bajo demanda.
		- **Imported KMS Key -** Sin rotación automática: manual usando alias (o on-demand si es simétrica).

☠️ La Trampa (Exam Hint):

- Casi siempre que escuches de encryption en AWS se referirán a KMS
- Las keys de KMS están atadas a sus regiones por lo que, si quieres trasladar tu objeto encriptado tienes que:
	- **EBS / RDS:** Copias el snapshot a la otra región y al copiarlo eliges una KMS key **de esa región** para re-cifrarlo (si no eliges ninguna, usa la `aws/ebs` de allá). La llave vieja no viaja.
	- **S3:** No hay snapshot; se usa replicación con una key en la región destino ([[🛡️ S3 Replication Encryption]]).
- **Key Policy -** Toda KMS key tiene su key policy, y sin permiso en la key policy las policies de IAM **no sirven de nada**. Para usar la key desde **otra cuenta** necesitas las dos: permiso en la key policy (cuenta dueña) **y** en la IAM policy (cuenta externa).
- **El límite de 4 KB -** La API `Encrypt` solo cifra hasta **4,096 bytes**. Para archivos grandes se usa **`GenerateDataKey`**: KMS te da una data key, cifras local con ella y guardas la copia cifrada de la key junto a los datos (envelope encryption).

---
🔗 **Fuentes**
- [AWS Key Management Service (overview)](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- [AWS KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html)
- [Rotate AWS KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html)
- [AWS KMS pricing](https://aws.amazon.com/kms/pricing/)
- [Key policies in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html)
- [Allowing users in other accounts to use a KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-modifying-external-accounts.html)
- [Encrypt (AWS KMS API Reference)](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html)
- [GenerateDataKey (AWS KMS API Reference)](https://docs.aws.amazon.com/kms/latest/APIReference/API_GenerateDataKey.html)
- [Copy an Amazon EBS snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copy-snapshot.html)
- [Replicating encrypted objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html)
