> 💡 Concepto: Es una protección extra frente a la capacidad de borrar de forma permanente los objetos (versiones) dentro de tus buckets. Quieres realizar un movimiento?… Cual es la contraseña?

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Code Generator -** Requieres un generador de codigo como google authenticator o un MFA hardware device.
	- [ ] **Root feature -** Solo root puede activar o desactivar MFA delete.a
	- [ ] **Versioning dependent -** Para poder usar S3 MFA delete el versionado debe de estar activado.
	- [ ] **CLI Dependent** - Solo se puede configurar a través de la consola de commandos (AWS CLI) o la API/SDK, no existe botón en la web.

☠️ La Trampa (Exam Hint):

- [ ] **Needed to.. -**
	- Borrar objetos de forma permanente.
	- Suspender el versionado de objetos dentro de un bucket.
- [ ] **Not needed to -**
	- Admitir versionado
	- Listar versiones borradas

---
🔗 **Fuentes**
- [Configuring MFA delete](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html)
