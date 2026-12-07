> 💡 Concepto: Es la SS que toma AWS a la configuración que tienen tus recursos, un gran aliado a la hora del compliance.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 Per Region (Por región)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The picture -** AWS config buscará guardar una “fotografía” de la configuración hacia los recursos que tienes en tu cuenta de AWS
	- [ ] **Reality vs Desire -** Cuando hablamos de AWS Config tu puedes indicarle las reglas que deseas para tus recursos y usará esas reglas para comparar con tu configuración actual y avisarte que recursos no cumplen con esos requisitos.
	- [ ] **Just a messenger -** Aunque si bien el servicio se encarga de realizar la comparación, no **previene** los cambios (no hace deny), solo avisa. Para resolverlo puedes usar sus **Remediations** (documentos de SSM Automation, manuales o automáticas) o programar un servicio que sepa responder ante tal situación.
	- [ ] **Aggregator -** Junta en un solo lugar la configuración y el compliance de **varias cuentas y varias regiones**.

☠️ La Trampa (Exam Hint):

- **Compliance tools -** Es muy importante saber diferenciar a CloudTrail de AWS Config, CloudTrail responde a la pregunta **quien lo hizo?** y AWS Config a **Como estaba antes de que lo cambiaran?**

---
🔗 **Fuentes**
- [Remediating Noncompliant Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)
- [Multi-Account Multi-Region Data Aggregation for AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/aggregate-data.html)
