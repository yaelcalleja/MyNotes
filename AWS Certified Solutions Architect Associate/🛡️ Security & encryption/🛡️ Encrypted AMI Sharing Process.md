> 💡 Concepto: Cuando creamos una AMI (Amazon Machine Image) que encriptamos de fuente y queremos compartir dicha AMI para que se use en otra cuenta.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Launch permission-** El primer paso es modificar el atributo de la imagen para añadir el permiso de “_Launch Permission_” que corresponde a la target AWS account.
	- [ ] **Shared KMS -** Como encriptamos nuestra AMI debemos compartir la key desde el source hacia el target (tiene que ser una **customer managed key**: las AMIs cifradas con la AWS managed key `aws/ebs` no se pueden compartir).
	- [ ] **IAM roles -** El IAM role de la persona que recibe la AMI debe tener permisos para DescribeKey, ReEncrypt*, CreateGrant, Decrypt
	- [ ] **Temporal key -** Opcionalmente al crear la EC2 instance con la AMI podemos especificar una nueva KMS key en su cuenta para re-encriptar sus volúmenes

☠️ La Trampa (Exam Hint):

- Este proceso vendrá en el examen.
- **"No puedo compartir mi AMI cifrada" →** Si sus snapshots están cifrados con la key default `aws/ebs` **no se puede compartir**. Tiene que estar cifrada con una **customer managed key** y compartir esa key con la otra cuenta.

---
🔗 **Fuentes**
- [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html)
- [AWS KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html)
