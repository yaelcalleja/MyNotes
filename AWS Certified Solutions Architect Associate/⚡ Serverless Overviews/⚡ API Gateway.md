> 💡 Concepto: El último elemento necesario para nuestra producción serverless, un servicio de API que se encarga de la comunicación entre tus clientes y tu estructura serverless en la nube (Lambda + DynamoDB).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Waiter -** Es nuestra herramienta para exponer nuestra arquitectura, lambda por sí sola solo tiene las _Function URLs_ (un endpoint HTTPS simple, sin API keys, usage plans ni cache), API realiza esa función por seguridad y eficiencia.
	- [ ] **Benefits -** API versioning, múltiples environments, manejo de seguridad, API keys, cache API responses, etc.
	- [ ] **Usual integrations -** Tenemos varias integraciones importantes: **Lambda Function** para invocar a una función, **HTTP** como un API común pero con los beneficios mencionados antes, **AWS Service** para exponer servicios de AWS.

☠️ La Trampa (Exam Hint):

- Cuando en el examen se hable de una arquitectura **completamente Serverless**, que escale automáticamente y, lo más importante, que necesitan **cobrarle a sus clientes o limitar el uso basándose en la cantidad de peticiones (requests)** que haga, pensamos en API gateway + Lambda function.

---
🔗 **Fuentes**
- [Creating and managing Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html)
