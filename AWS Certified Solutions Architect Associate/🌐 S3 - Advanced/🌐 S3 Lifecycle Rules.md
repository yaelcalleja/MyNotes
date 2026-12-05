> 💡 Concepto: Como se van a almacenar tus datos dependiendo de su uso

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **S3 Analytics**: Información que nos brinda Amazon para saber donde poner nuestros objetos y como construir sus reglas.
	- [ ] **Jerarquía:** Cuando construyamos nuestras reglas se usa la jerarquía con el tiempo, es decir cuánto tiempo para mover de standard a glacier por ejemplo.

☠️ La Trampa (Exam Hint):

- Amazon analytics no funciona en One Zone IA ni en glacier: solo recomienda pasar de Standard a Standard-IA
- **Amazon requester pays:** Cuando se almacena y usa un bucket se le cobra al dueño del bucket tanto el almacenamiento como el tráfico que tiene de consultas y descargas, ahí es donde Amazon requester pays entra, el que pide el paquete paga por la descarga y el tráfico, el dueño solo paga el almacenamiento del objeto. (El requester tiene que tener cuenta para funcionar).

---
🔗 **Fuentes**
- [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)
- [Amazon S3 analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html)
- [Using Requester Pays general purpose buckets for storage transfers and usage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html)
