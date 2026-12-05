> 💡 Concepto: Una clase adicional para los objetos dentro de los buckets (solo en **directory buckets**), mas rapida, con poca latencia, requests mas baratas (el storage es mas caro) pero ubicada en una sola Availability zone.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **High Performance:** Es muy rápida 100,000s request por segundo.
	- [ ] **Low latency:** Procesa esa cantidad de request con apenas milisegundo
	- [ ] **Low cost:** Las requests son hasta 80% mas baratas que S3 standard, pero el GB guardado cuesta ~5x mas ($0.11 vs $0.023).

☠️ La Trampa (Exam Hint):

- [ ] **AZ locked:** Solo existe en una AZ por lo que si se llegara a caer se pierde la data.

---
🔗 **Fuentes**
- [High performance workloads – S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html)
- [Amazon S3 FAQs](https://aws.amazon.com/s3/faqs/)
- [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/)
- [Amazon S3 Express One Zone reduces storage and request prices](https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-s3-express-one-zone-reduces-storage-request-prices)
- [Understanding and managing Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)