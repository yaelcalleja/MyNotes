> 💡 Concepto: Como realizar la lógica IAM para conseguir lo que estamos deseando aplicar a nuestros usuarios.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **You can but you can’t -** Dentro de todo lo que compone a IAM existe algo llamado **IAM permission boundaries,** este sistema nos permite aplicar limitaciones a cualquier usuario o role IAM, es de mayor jerarquía, por lo que si tu role te da acceso a todo pero tus boundaries te limitan solo a S3, solo podrás usar S3 sin importar el role que tengas.
	- [ ] **How a good IAM looks-** Una excelente práctica es usa Organizations SCP, Permissions boundary e Identify-based policy para manejar todos los permisos, esto nos permite delegar responsabilidades de admin sin convertir a nadie en admin, permitir a los desarrolladores crear sus propios permisos estando seguros de que no pueden escalar sus propios privilegios y se vuelven útiles para restringir cosas a un usuario específico.

☠️ La Trampa (Exam Hint):

- **Only user, not group:** En el caso de IAM boundaries, esas limitaciones se realizan por usuario y no por grupo.
- Lógica visual.
- **El Deny explícito siempre gana:** Un `Deny` explícito en una identity-based policy, en una resource-based policy o en una SCP **le gana a cualquier Allow**. Y si nada dice Allow, el default es Deny.


- **How to -** Un documento para poder visualizar como usar la lógica IAM: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html

---
🔗 **Fuentes**
- [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)
