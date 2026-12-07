> 💡 Concepto: La bóveda para almacenar secretos en la nube, tiene integraciones nativas para mantener seguros tus secretos.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **RDS partner-** Este servicio tiene perfecta sinergia con RDS, esto por qué las DataBase key pueden ser almacenadas aquí con mucha facilidad y seguridad.
	- [ ] **Some benefits -** Para no terminar describiendo al mismo servicio anterior, es importante conocer que con Secrets Manager puedes forzar la rotación de tus secretos cada X días, por medio de lambda automatizar la generación de secrets en rotación, secrets encriptados por medio de KMS.
	- [ ] **Multi-Region Secrets -** Puedes replicar tus secretos a lo largo de multiples regiones, Secret Manager mantiene read replicas en sincronización con el primary Secret.

☠️ La Trampa (Exam Hint):

- **Freemium vs Premium -** En el apartado anterior encontramos uno de los servicios que nos ayudan a hacer lo mismo que este servicio pero con unas consideraciones, el anterior es relativamente gratis, en cambio Secrets Manager es de paga (Cobro mensual por secreto y por llamada.
- **RDS helper -** Cuando en el examen pregunte por una herramienta para almacenar secrets keys con integración a RDS, pensamos regularmente en esta herramienta

---
🔗 **Fuentes**
- [Replicate AWS Secrets Manager secrets across Regions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create-manage-multi-region-secrets.html)
- [AWS Secrets Manager pricing](https://aws.amazon.com/secrets-manager/pricing/)
