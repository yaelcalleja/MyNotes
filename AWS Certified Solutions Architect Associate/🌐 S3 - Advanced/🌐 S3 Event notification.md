> 💡 Concepto: Lo que hace es hacer la chamba de reconocer eventos dentro de tu bucket y poder pasarlo a cualquier feature de Amazon

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Events:** Pueden ser como creación, movimientos, eliminación y restauración de los objetos
	- [ ] **Name filtering:** Permite filtrar entre los distintos objetos usando sufijos (suffix) y prefijos (prefix)
	- [ ] **Random delivery:** Suele ser rápido en generar el evento y entregarlo (segundos) pero puede tardar minutos.
	- [ ] **Event targets:** SQS, Lambda y SNS
	- [ ] **Amazon event bridges:** Todos los eventos terminan aquí y posteriormente al crearle reglas se pueden distribuir los eventos a 18 servicios distintos de AWS.

☠️ La Trampa (Exam Hint):

**IAM Permissions:** No usamos IAM roles, en su lugar usamos resources access policies para que otros features puedan acceder a esa data de eventos.