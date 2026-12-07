> 💡 Concepto: El FTP de AWS para mover tu data dentro y fuera de S3 o Amazon EFS

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Protocol support -** AWS Transfer for FTP, AWS Transfer for FTPS, SFTP y AS2 (B2B)
	- [ ] **API alternative -** Por si no quieres usar el API de S3 se usa este servicio.
	- [ ] **Pago -** Por endpoint por hora + data transfer en GB.
	- [ ] **Autenticación -** Los usuarios pueden vivir en el servicio (service managed), en tu **Active Directory** (AWS Directory Service) o en tu propio IdP vía **Lambda / API Gateway** (custom).

☠️ La Trampa (Exam Hint):

Se asigna un IAM role para permitir subir por el servicio FTP

---
🔗 **Fuentes**
- [AWS Transfer Family FAQs](https://aws.amazon.com/aws-transfer-family/faqs/)
- [AWS Transfer Family pricing](https://aws.amazon.com/aws-transfer-family/pricing/)
- [Edit identity provider configuration](https://docs.aws.amazon.com/transfer/latest/userguide/configuring-servers-edit-custom-idp.html)
