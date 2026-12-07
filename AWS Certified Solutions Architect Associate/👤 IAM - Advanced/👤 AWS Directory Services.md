> 💡 Concepto: El active directory de AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **AD friendly -** Si bien AWS tiene su propia versión de AD, también tiene conexión con el ad de Microsoft.
	- [ ] **Simple AD -** Esta es la versión de AWS, vive única y exclusivamente en AWS, está basado en Samba 4. No soporta relaciones de confianza (Trust Relationships) con un Active Directory local. (Ojo: Simple AD ya no acepta clientes nuevos).
	- [ ] **2 options-** Como se mencionaba es probable conectar con un AD de Microsoft y para ello tenemos las siguientes opciones;
		- **AWS Managed Microsoft AD:** Te permite crear tu propio AD en AWS y manipular los usuarios de tu AD local de igual forma (Son un equipo, ambos dictan los cambios y ambos permiten realizar operaciones). Funciona estrictamente a través de lo que se llama una Trust Relationship (Relación de Confianza)
		- **AD Conector:** AWS actua como un proxy que redirige a tu AD local todo el tráfico, los usuarios se manejan en el AD local (AWS solo es mensajero, tu ad tiene el control.)

☠️ La Trampa (Exam Hint):

El examen pondrá un escenario donde la empresa ya tiene un Active Directory (On-Premises) en sus oficinas y quiere integrarlo con AWS. Tienes que elegir el servicio correcto basándote en un detalle minúsculo:

- **El escenario pide AD Connector:** Si el problema dice _"La empresa tiene políticas de seguridad estrictas que prohíben almacenar contraseñas o credenciales en la nube"_. ➡️ Usas **AD Connector** (el proxy).
- **El escenario pide Managed Microsoft AD:** Si el problema dice _"La empresa quiere crear una relación de confianza (Trust Relationship)", "quieren usar AWS como un respaldo de su AD local"_, o _"necesitan unir instancias EC2 a un dominio"_. ➡️ Usas **AWS Managed Microsoft AD**.

---
🔗 **Fuentes**
- [What is AWS Directory Service?](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html)
- [Simple AD](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_simple_ad.html)
- [Getting started with AD Connector](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/prereq_connector.html)
