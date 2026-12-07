> 💡 Concepto: Un servicio de Machine Learning que detecta y retorna información útil en un texto clínico no estructurado.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Examples -** Resultados de estudios, notas del caso, las cuentas médicas, notas físicas, etc.
	- [ ] **PHI detector -** Usa NLP para detectar Protected Health Information (PHI) y facilita el uso de los mismos.
	- [ ] **Workflow -** Guardas tus documentos en Amazon S3, lo analísas en tiempo real con Kinesis Data Firehose o usas Amazon Transcribe para transcribir la conversación del paciente en texto que puede ser analizado por este servicio.

☠️ La Trampa (Exam Hint):

- **Comprehend vs Comprehend Medical -** Si el texto es **clínico** (notas del doctor, recetas) o piden detectar **PHI** → Comprehend **Medical**. Texto normal (emails, reseñas) → Comprehend a secas.
- **Si viene en audio -** Primero **Transcribe** (voz → texto) y luego Comprehend Medical. Comprehend no escucha audio.

---
🔗 **Fuentes**
- [What is Amazon Comprehend Medical?](https://docs.aws.amazon.com/comprehend-medical/latest/dev/comprehendmedical-welcome.html)
- [What is Amazon Comprehend?](https://docs.aws.amazon.com/comprehend/latest/dg/what-is.html)
- [What is Amazon Transcribe?](https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html)
