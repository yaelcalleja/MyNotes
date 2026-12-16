> 💡 Concepto: El detector de puertas abiertas hacia afuera: revisa tus policies y te avisa qué recursos puede usar alguien que está fuera de tu cuenta u organización.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Zone of trust -** Al crear el analyzer eliges tu zona de confianza: **una cuenta** o **toda la organización**. Lo que venga de adentro es de confianza; lo de afuera genera un **finding**.
	- [ ] **External access -** Lee las resource-based policies (bucket policies, trust policies de roles, key policies de KMS, SQS, SNS, Lambda, Secrets Manager, snapshots de EBS/RDS, etc.) y saca un finding por cada recurso compartido hacia afuera: otra cuenta, acceso público/anónimo o usuarios federados. Se vuelve a revisar solo cuando cambias una policy.
	- [ ] **Unused access -** Otro tipo de analyzer que encuentra roles, access keys y passwords que nadie usa, y permisos que sobran (este sí es de paga).
	- [ ] **Policy validation & generation -** Valida tus policies contra la gramática y las best practices antes de guardarlas, y puede **generar** una policy de mínimo privilegio a partir de lo que un rol hizo de verdad según CloudTrail.

☠️ La Trampa (Exam Hint):

- **Los tres "Access" -** "¿Qué recursos están expuestos a cuentas externas o al público?" → **Access Analyzer**. "¿Qué servicios usó este rol para quitarle los demás?" → **Access Advisor** (last accessed). "¿Qué usuarios no tienen MFA o tienen llaves viejas?" → **Credential Report** ([[👤 IAM (Identity and Access Management)]]).
- **Es regional -** El análisis de external access solo ve los recursos de la región donde lo activas: necesitas **un analyzer por región** donde tengas recursos.

---
🔗 **Fuentes**
- [What is IAM Access Analyzer?](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
