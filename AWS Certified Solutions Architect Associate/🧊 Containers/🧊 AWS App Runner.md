> 💡 Concepto: Servicio que nos hace la vida más fácil a la hora de desplegar una app en nuestra nube. (Ojo: ya no acepta clientes nuevos; AWS recomienda **ECS Express Mode**).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **No infrastructure knowledge -** No necesitas conocer nada de infraestructura para lanzar la app.
	- [ ] **The less the better -** Solo comienzas con tu image del contenedor o tu código y se arma y despliega automáticamente.
	- [ ] **Benefits -** Tiene escalado automático, alta disponibilidad, load balancer, encriptación, VPC access support, conexión con Bases de Datos, cache y servicios de queue.

☠️ La Trampa (Exam Hint):

NO usar el bucket de los logs que quieres guardar, para guardar el archivo de los logs, eso es un loop infinito porque cada cambio dentro del bucket dispara un record, ese record se guarda en el archivo y después invoca al log de regreso porque se volvió a cambiar el mismo bucket, entonces se vuelve infinito y llenara el espacio dentro de tu bucket.

---
🔗 **Fuentes**
- [What is AWS App Runner?](https://docs.aws.amazon.com/apprunner/latest/dg/what-is-apprunner.html)
