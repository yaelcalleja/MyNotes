> 💡 Concepto: El tramite entre tu active directory y la nube, te permite administrar una cuenta que vive en tu active directory (ya sea local o en la nube) para que tenga acceso a sus recursos en la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Big corp -** Imagina que un solo usuario administra 50 cuentas aws diferentes de una empresa y si cambia su contraseña hay que modificar las 50, en este caso este servicio lo que hace es consultar un servicio unificado que bien puede ser tu active directory y pedirle que haga login ahí, si todo sale bien en ese login AWS le da acceso a esas 50 por confianza del active directory, además si hace cambios de contraseñas lo hace solo en el active directory, en aws no porque aws ya confía en lo que el AD le dice.
	- [ ] **SAML Guard-** Usa el lenguaje SAML2.0 para el manejo de credenciales.
	- [ ] **Permission Sets -** En este servicio usamos los grupos de tu AD para darles un permission sets que se hereda a todo el grupo (ej: permiso a cuenta de development a todo el departamento de developers de mi AD).
	- [ ] **1 To Many -** Para este servicio es importante comprender a cuentas de AWS como servicios y a las cuenta del AD como las personas, 1 sola persona adquiere varias cuentas porque trabaja con más de un servicio, separa AD para manejo de personas con cuentas AWS para manejo de servicios.
	- [ ] **Guaranteed permission but not all permission -** Pero como podemos imaginar, no queremos que un solo usuario tenga tantos privilegios por seguridad, por ello, este mismo servicio tiene algo llamado **Fine-grained Permission and assignments** que nos ayuda a decirle a aws, esta persona tiene permiso de entrar a esta cuenta pero solo a estos servicios.

☠️ La Trampa (Exam Hint):

- Tienes una corporación grande que usa AD, este es tu servicio.

---
🔗 **Fuentes**
- [What is IAM Identity Center?](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
