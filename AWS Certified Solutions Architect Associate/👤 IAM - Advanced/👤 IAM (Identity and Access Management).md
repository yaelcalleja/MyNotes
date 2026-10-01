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