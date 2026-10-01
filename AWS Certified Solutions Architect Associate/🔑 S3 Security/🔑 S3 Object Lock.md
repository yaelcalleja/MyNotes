> 💡 Concepto: Similar a los Vault Lock de Glacier pero con un par de diferencias, en este se aplica para los objetos de cualquier tipo de bucket dentro de S3 a excepción de glacier.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **WORM -** Arquitectura hecha para “Write Once Read Many” (Escribe una vez, lee muchas veces).
	- [ ] **Each One -** A diferencia de glacier, aquí se aplican las reglas de locked por cada objeto dentro del bucket.
	- [ ] **Legal Hold -** Protege el objeto de forma indefinida y puede removerse unicamente con un usuario IAM que tenga los permisos para usar el “s3:PutObjectLegalHold”
	- [ ] **Retention Modes -**
		- Retention mode - Compliance:
			- Los objetos no pueden ser sobrescritos o borrados por nadie (ni root).
			- Los tiempos de retención en locked no pueden ser cambiados o acortados.
		- Retention mode - Governance:
			- La mayoría de usuarios no pueden borrar o sobrescribir los objetos, a excepción de algunos usuarios.
			- Para saltarse el candado de Governance, el usuario necesita tener un permiso muy específico en su política IAM llamado `s3:BypassGovernanceRetention`, y además, al momento de querer borrarlo por la terminal (CLI), tiene que mandar un _header_ especial diciendo "sí, quiero saltarme el candado". AWS lo hace así para que ni el Admin pueda borrarlo por "accidente".

☠️ La Trampa (Exam Hint):

- Para poder usar S3 Object Lock, es necesario haber habilitado el versionado.
- Para usar tanto Compliance como Governance, necesitamos establecer un periodo en el que el objeto sera protegido (Dicho periodo se puede extender).