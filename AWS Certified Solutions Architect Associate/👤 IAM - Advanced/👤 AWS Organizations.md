> 💡 Concepto: El mejor amigo del IAM, un lugar para manejar todas tus cuentas de AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The egg basket -** Como en las inversiones no pondrías todo tu dinero en una sola inversión por seguridad, en AWS no pones bases de datos, cybersecurity tools, etc. En una sola cuenta, harías varias cuentas para cada rol. Organizations es el que tiene todos los privilegios de cada cuenta.
	- [ ] **Tag policies -** Son unas reglas de estandarización para los nombres que tienen nuestro organizations, evita que existan nombres similares pero no iguales que pueden confundir (ej: dev: Prod, Developer: Produccion, D:p) y previene que ciertos perfiles hagan cambios en recursos que no tienen sus tags

☠️ La Trampa (Exam Hint):

- **Compliance tools -** Es muy importante saber diferenciar a CloudTrail de AWS Config, CloudTrail responde a la pregunta **quien lo hizo?** y AWS Config a **Como estaba antes de que lo cambiaran?**