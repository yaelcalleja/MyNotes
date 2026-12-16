> 💡 Concepto: Es el portero del edificio. Define _quién_ entra (Authentication) y _qué_ puede tocar (Authorization).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Users:** Personas físicas (empleados)
	- [ ] **Groups:** Colección de usuarios (Departamento)
	- [ ] **Roles:** Para **Servicios** internos (ej. una EC2 que quiere hablar con S3)
	- [ ] **Least Privilege:** Dar SIEMPRE el mínimo permiso necesario.
	- [ ] **MFA:** Obligatorio para Root y usuarios con altos privilegios.

☠️ La Trampa (Exam Hint):

Nunca uses la cuenta **Root** para tareas diarias (solo para setup inicial) . Las Policies son documentos **JSON**
- **Acceso entre cuentas →** Un **Role** en la cuenta destino con trust policy hacia la otra cuenta; el usuario hace `sts:AssumeRole` y recibe **credenciales temporales**. Nunca compartas access keys.
- **Auditar usuarios →** **Credential Report** (lista de usuarios y estado de passwords, access keys y MFA) y **Last Accessed** (qué servicios usó cada quien, para quitar permisos de sobra = least privilege).
- Los SDK y la CLI buscan credenciales en un **orden fijo** (la "cadena de proveedores de credenciales"): primero los parámetros del código, luego las variables de entorno, luego el archivo `~/.aws/credentials`, y **casi al final** el rol de la instancia

---
🔗 **Fuentes**
- [Access for an IAM user in another AWS account that you own](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [Generate credential reports for your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html)
- [Refine permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html)
