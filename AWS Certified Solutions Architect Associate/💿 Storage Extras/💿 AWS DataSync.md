> 💡 Concepto: El flete que mueve tu data de un punto A a un punto B y el asistente que sincroniza tu data.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Movements helper -** Cualquier movimiento que necesites realizar de tu data en site o de otra nube a AWS, DataSync te ayuda. Desde on-premise necesitas instalar un **agent** (entre servicios AWS no).
	- [ ] **Synchronize tool -** Permite sincronizar en S3, EFS, FSx.
	- [ ] **Replication schedule -** Permite sincronizar data pero NO es continuo: la replicación se agenda (hourly, daily, weekly) o se corre manual.
	- [ ] **Directo a Glacier -** Puede escribir directo en la storage class que elijas, incluidas Glacier Flexible Retrieval y Deep Archive (los objetos de menos de 40 KB se quedan en Standard).

☠️ La Trampa (Exam Hint):

**Metadata friendly -** Este es el único que permite preservar la metadata (como seguridad de los archivos, etc) así que si preguntan por una replica que conserve el metadata de inmediato pensamos en DataSync

---
🔗 **Fuentes**
- [What is AWS DataSync? (DataSync User Guide)](https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html)
- [AWS DataSync FAQs](https://aws.amazon.com/datasync/faqs/)
- [Configuring AWS DataSync transfers with Amazon S3](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html)
