> 💡 Concepto: Otro uso de los access points pero esta vez para ahorrar dinero y usar funciones lambda en nuestros buckets

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **AP Architecture -** Permite que usemos los AP para dar acceso a las funciones de lambda y que ellas regresen la información procesada a quien la necesite.
	- [ ] **Bucket saver -** Para evitar tener que crear buckets nuevos para almacenar información que requiere ser únicamente procesada o enriquecida, usamos estas funciones que usan código y nos ahorran dinero y espacio para usarlo en la info que de verdad se necesitad.
	- [ ] **On the fly -** Lambda se encargara de procesar la data en el momento y de regresar la data de forma procesada ahorrando dinero en espacio de S3

☠️ La Trampa (Exam Hint):

- **El Escenario:** Tienes un archivo en S3 con la nómina y los números de seguridad social de toda la empresa. Recursos Humanos necesita ver el archivo completo, pero los desarrolladores solo necesitan los nombres para hacer pruebas.
	- **El Exam Hint:** La respuesta automática en el examen para "enmascarar u ocultar datos sensibles (PII - Personal Identifiable Information) al vuelo para diferentes usuarios" es **S3 Object Lambda**. Creas una función en Python (Lambda) que cambie los números de seguridad social por `**-***-1234` antes de entregarle el archivo al desarrollador.
- ¡S3 Object Lambda **NO** funciona si intentas acceder al bucket directamente! Para usarlo, tienes que crear un Access Point y encima de ese Access Point creas un **Object Lambda Access Point.** El desarrollador tiene que pedirle el archivo a este último eslabón, no al bucket**.**
- Ojo: desde el 7 de noviembre de 2025 S3 Object Lambda **ya no está disponible para clientes nuevos** (solo los que ya lo usaban y algunos partners de APN). Las alternativas que recomienda AWS: invocar Lambda por CloudFront, API Gateway o Function URLs, o procesar la data en la app cliente.

---
🔗 **Fuentes**
- [Transforming objects with S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transforming-objects.html)
- [Amazon S3 Object Lambda availability change](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html)
- [Tutorial: Detecting and redacting PII data with S3 Object Lambda and Amazon Comprehend](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-object-lambda-redact-pii.html)
