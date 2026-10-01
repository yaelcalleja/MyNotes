> 💡 Concepto: AWS cuida tus claves de encryption, tu solo usas los recursos.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Capabilities -** Al ser un servicio de AWS tiene integración nativa con IAM, auditorias con CloudTrail e integración nativa a la mayoría de servicios de AWS (EBS, S3, RDS, etc).
	- [ ] **Flavors -** Aquí detallamos los dos tipos de encriptación:
		- **Symmetric (AES-256 keys):** Una única key que encripta y desencripta tus objetos de AWS, nunca tiene acceso al KMS key desencriptado (Se necesita llamar a KMS API para usarla).
		- **Asymmetric (RSA y ECC key pairs):** Se tiene un par de keys una pública (la que encripta la data) y otra privada (que desencripta la data). Se tiene acceso la key publica (descargándola) pero nunca a la privada.
	- [ ] **Distributions -** Ahora detallamos los tipos de KMS key existentes:
		- **AWS Owned Keys**: Son gratuitas, son las que están por default y entre ellas se encuentran las: SSE-S3, SSE-SQS, SSE-DDB (Existen pero tu nunca las manejas).
		- **AWS Managed Keys**: Son gratuitas pero solo puedes usarla con el servicio que está asociada, suele empezar con aws/ y después el service (ej: aws/rds).
		- **Keys propias creadas en KMS**: 1$ per month
		- **Keys propias importadas**: 1$ per month + ($0.03 / 1000 calls) por llamada a la API
	- [ ] **Distributions V2 -** Y finalmente las Automatic Key rotation:
		- **AWS-managed KMS key**: Rota automáticamente cada año.
		- **Customer-managed KMS key:** Se debe de habilitar es automática y bajo demanda.
		- **Imported KMS Key -** Capacidad de rotación limitada a manual usando alias.

☠️ La Trampa (Exam Hint):

- Casi siempre que escuches de encryption en AWS se referirán a KMS
- Las keys de KMS están atadas a sus regiones por lo que, si quieres trasladar tu objeto encriptado tienes que:
	- Tomar un snapshot del objeto encriptado (al ser un snapshot de un objeto ya con su KMS, usará la misma llave que tenía)
	- Una vez trasladado de región el objeto necesitará que lo volvamos a encriptar con una llave nueva