> 💡 Concepto: Una clase adicional para los objetos dentro de los buckets, mas rapida, con poca latencia 50% mas barata pero ubicada en una sola Availability zone.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **High Performance:** Es muy rápida 100,000s request por segundo.
	- [ ] **Low latency:** Procesa esa cantidad de request con apenas milisegundo
	- [ ] **Low cost:** Es 50% mas barato que S3 standard.

☠️ La Trampa (Exam Hint):

- [ ] **AZ locked:** Solo existe en una AZ por lo que si se llegara a caer se pierde la data.