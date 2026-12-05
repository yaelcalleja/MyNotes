> 💡 Concepto: Scripting especializado en trabajar con los objetos de S3

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Multi-Benefit**: Al hacer operaciones en S3 Batch Op podemos usar reintentos automaticos, da un reporte final detallado y usa los servidores de AWS para hacerlo en minutos.
	- [ ] **Feature Adapted:** Hay funciones de S3 como Athena para consultar y filtrar objetos. Usas _S3 Inventory_ para generar un reporte en CSV de todos tus archivos → Usas _Athena_ para filtrar ese CSV (ej. "dame solo los que no estén encriptados") → Le pasas esa lista filtrada a _Batch Operations_ para que trabaje.
	- [ ] **Lambas!**: Puede invocar funciones lambda masiva mente !

☠️ La Trampa (Exam Hint):

Por medio de batch operations podemos encriptar de golpe todos los objetos dentro de un bucket

---
🔗 **Fuentes**
- [Performing object operations in bulk with Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)
- [Amazon S3 Batch Operations](https://aws.amazon.com/s3/features/batch-operations/)
