> 💡 Concepto: Es la SS que toma AWS a la configuración que tienen tus recursos, un gran aliado a la hora del compliance.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 Per Region (Por región)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The picture -** AWS config buscará guardar una “fotografía” de la configuración hacia los recursos que tienes en tu cuenta de AWS
	- [ ] **Reality vs Desire -** Cuando hablamos de AWS Config tu puedes indicarle las reglas que deseas para tus recursos y usará esas reglas para comparar con tu configuración actual y avisarte que recursos no cumplen con esos requisitos.
	- [ ] **Just a messenger -** Aunque si bien el servicio se encarga de realizar la comparación, no hará el trabajo de resolverlo, solo de avisar, para poder resolverlo usamos su indicador y programamos un servicio que sepa responder ante tal situación.

☠️ La Trampa (Exam Hint):

- **Compliance tools -** Es muy importante saber diferenciar a CloudTrail de AWS Config, CloudTrail responde a la pregunta **quien lo hizo?** y AWS Config a **Como estaba antes de que lo cambiaran?**