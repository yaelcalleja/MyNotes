> 💡 Concepto: Servicio que nos hace la vida más fácil a la hora de desplegar una app en nuestra nube. (Ojo: ya no acepta clientes nuevos; AWS recomienda **ECS Express Mode**).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **No infrastructure knowledge -** No necesitas conocer nada de infraestructura para lanzar la app.
	- [ ] **The less the better -** Solo comienzas con tu image del contenedor o tu código y se arma y despliega automáticamente.
	- [ ] **Benefits -** Tiene escalado automático, alta disponibilidad, load balancer, encriptación, VPC access support, conexión con Bases de Datos, cache y servicios de queue.

☠️ La Trampa (Exam Hint):

- **El escenario de App Runner:** "Desplegar una web app o API desde una imagen de contenedor o código fuente, **sin saber de infraestructura**, con HTTPS, balanceo y auto scaling incluidos" → App Runner (vs ECS/EKS donde tú armas el clúster).
- **Ojo:** ya no acepta clientes nuevos; si en la vida real te toca, AWS recomienda **ECS Express Mode**. En preguntas viejas del examen puede seguir saliendo como respuesta.

---
🔗 **Fuentes**
- [What is AWS App Runner?](https://docs.aws.amazon.com/apprunner/latest/dg/what-is-apprunner.html)
