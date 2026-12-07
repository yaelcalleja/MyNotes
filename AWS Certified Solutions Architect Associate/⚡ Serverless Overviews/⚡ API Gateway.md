> 💡 Concepto: El último elemento necesario para nuestra producción serverless, un servicio de API que se encarga de la comunicación entre tus clientes y tu estructura serverless en la nube (Lambda + DynamoDB).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Waiter -** Es nuestra herramienta para exponer nuestra arquitectura, lambda por sí sola solo tiene las _Function URLs_ (un endpoint HTTPS simple, sin API keys, usage plans ni cache), API realiza esa función por seguridad y eficiencia.
	- [ ] **Benefits -** API versioning, múltiples environments, manejo de seguridad, API keys, cache API responses, etc.
	- [ ] **Usual integrations -** Tenemos varias integraciones importantes: **Lambda Function** para invocar a una función, **HTTP** como un API común pero con los beneficios mencionados antes, **AWS Service** para exponer servicios de AWS.
	- [ ] **Endpoint types -** **Edge-optimized** (default, para clientes en todo el mundo), **Regional** (clientes en la misma región) y **Private** (solo desde tu VPC vía Interface Endpoint).
	- [ ] **Throttling -** API Gateway limita las peticiones por segundo por cuenta y región; si te pasas, el cliente recibe **429 Too Many Requests**. Puedes poner límites por stage/método o por cliente con usage plans.

☠️ La Trampa (Exam Hint):

- Cuando en el examen se hable de una arquitectura **completamente Serverless**, que escale automáticamente y, lo más importante, que necesitan **cobrarle a sus clientes o limitar el uso basándose en la cantidad de peticiones (requests)** que haga, pensamos en API gateway + Lambda function.

---
🔗 **Fuentes**
- [Creating and managing Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html)
- [API endpoint types for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-endpoint-types.html)
- [Throttle requests to your REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html)
