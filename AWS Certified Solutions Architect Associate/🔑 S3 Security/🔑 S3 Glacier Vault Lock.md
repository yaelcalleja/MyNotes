> 💡 Concepto: Es una policy para crear y nunca borrar un objeto dentro de un vault de Glacier.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **WORM -** Arquitectura hecha para “Write Once Read Many” (Escribe una vez, lee muchas veces).
	- [ ] **Vault Lock Policy -** Es creada para evitar que cualquiera (incluso root) pueda borrar el objeto mencionado en la policy.
	- [ ] **Policy locked -** Se bloquea la policy para evitar que sea editada y/o borrada en un futuro.

☠️ La Trampa (Exam Hint):

Para los Glacier vault, la policy se aplica para todo objeto dentro del vault, a diferencia de los demás tipos de bucket que es por cada objeto.

Para activarlo, primero lo "inicias", AWS te da **24 horas** para probar que tu política no tenga errores, y dentro de esas 24 horas la bloqueas (Lock); si no la bloqueas a tiempo, la policy se borra y empiezas de nuevo. Una vez bloqueada, ya no hay marcha atrás, ni contactando a soporte de AWS.

Ojo: el Glacier "original" de vaults ya no acepta clientes nuevos; para lo nuevo se usan las S3 Glacier storage classes + S3 Object Lock.

---
🔗 **Fuentes**
- [Amazon Glacier Vault Lock](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html)
