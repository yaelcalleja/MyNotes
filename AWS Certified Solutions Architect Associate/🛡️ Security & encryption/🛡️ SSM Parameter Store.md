> 💡 Concepto: La bóveda centralizada para configuraciones y credenciales en la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Some charms -** Es serverless, escalable, durable, fácil SDK, seguridad a través de IAM, version tracking of configurations/ secrets, notificaciones con EventBridge, integración con CloudFormation.
	- [ ] **Linux Filesystem like -** En su interior se almacenan los objetos como un sistema de archivos en Linux, es decir, dentro de carpetas con un orden jerárquico de carpetas.
	- [ ] **Parameter Policies -** Uno de los features más importantes son sus parameter policies, son políticas aplicables a tus objetos almacenados aquí (por ejemplo un TTL (Time To Live). Solo existen en el tier **Advanced** (de paga, hasta 8 KB); el **Standard** es gratis (hasta 4 KB) y no tiene policies.

☠️ La Trampa (Exam Hint):

- Este proceso vendrá en el examen.

---
🔗 **Fuentes**
- [Assigning parameter policies in Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html)
- [Choosing parameter tiers in Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html)
