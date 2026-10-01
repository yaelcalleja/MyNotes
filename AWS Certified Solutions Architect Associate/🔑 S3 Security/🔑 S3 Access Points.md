> 💡 Concepto: La forma mas optima de administrar quien y quien no puede acceder a cierta data dentro de tu bucket.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Groups & Prefix -** Para que los access points funcionen, le asignamos a un grupo especifico del IAM un prefix del bucket, ej; (grupo = finanzas → prefix = /finance/)
	- [ ] **Security tool -** Diseñado para dar el mínimo privilegio, creando una arquitectura Zero trust.
	- [ ] **rw -** A cada policy que le damos tenemos que decidir si pueden escribir, leer o ambos.
	- [ ] **Firewall like -** Actúa similar a un firewall pero para grupos de usuarios y prefijos de un bucket, previniendo que recursos humanos tenga capacidad de leer nuestra tabla de ventas por ejemplo.
	- [ ] **Size limit solver -** Resuelve el problema del límite de 20 KB de las Bucket Policies al dividir los permisos en políticas más pequeñas por cada Access Point

☠️ La Trampa (Exam Hint):

- Cada AP tiene su propio DNS name (internet origin o VPC origin) y una AP policy.
- Podemos definir que se acceda a la información de un Bucket por medio de una VPC utilizando una endpoint policy que permita a una VPC endpoint conectarse desde ella hacia el bucket ( por ejemplo que una instancia EC2 que necesita datos de tu bucket se conecte a ese AP por medio de la VPC y que entonces sea capaz de recibir esa info de forma directa)
- Para que el Access Point funcione, la política original del Bucket (Bucket Policy) tiene que tener una línea que diga literalmente: _"Yo, el Bucket, le delego el control a este Access Point"_. Además, si el Bucket tiene un **Explicit Deny** para alguien, el Access Point no puede sobrescribir ese "No". El "No" siempre gana.