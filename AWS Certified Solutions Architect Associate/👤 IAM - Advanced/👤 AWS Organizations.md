> 💡 Concepto: El mejor amigo del IAM, un lugar para manejar todas tus cuentas de AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The egg basket -** Como en las inversiones no pondrías todo tu dinero en una sola inversión por seguridad, en AWS no pones bases de datos, cybersecurity tools, etc. En una sola cuenta, harías varias cuentas para cada rol. Organizations es el que tiene todos los privilegios de cada cuenta.
	- [ ] **Tag policies -** Son unas reglas de estandarización para los nombres que tienen nuestro organizations, evita que existan nombres similares pero no iguales que pueden confundir (ej: dev: Prod, Developer: Produccion, D:p) y, si activas el _enforcement_, bloquea las operaciones de tagging que no cumplen la policy (los recursos sin tags no se evalúan)
	- [ ] **OU Organizational Unit -** Es una **carpeta** dentro de Organizations para agrupar cuentas. La organización es un árbol:
	Root (la raíz)
    ├── OU Security
    │   ├── cuenta Log Archive
    │   └── cuenta Audit
    ├── OU Produccion
    │   ├── cuenta Tienda-Prod
    │   └── cuenta Pagos-Prod
    └── OU Desarrollo
      ├── cuenta Tienda-Dev
      └── OU Sandbox        (una OU puede tener OUs dentro)
          └── cuenta Pruebas-Yael

☠️ La Trampa (Exam Hint):

- **SCPs (Service Control Policies) -** Ponen el **máximo** de permisos de las cuentas miembro, pero **NO dan permisos** (igual necesitas IAM). Y ojo: **no afectan a la management account**.
- **Consolidated Billing -** Una sola factura para todas las cuentas, y se suma el uso para **descuentos por volumen**, **Reserved Instances** y **Savings Plans** compartidos.

---
🔗 **Fuentes**
- [Tag policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)
- [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)
- [Consolidating billing for AWS Organizations](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/consolidated-billing.html)
