> 💡 Concepto: El reporte generado para administrar tus buckets, tiene de todo para optimizar costos, detectar anomalías de seguridad, ente otros

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Easy Report:** Nos ayuda a generar reportes de tus buckets de forma dinámica, tales como métricas, dashboards, etc.
	- [ ] **Summary metrics:** Da información general de lo que se encuentra dentro de tus buckets; cuantos objetos, bytes, etc.
	- [ ] **Cost Optimization metric:** Información para optimizar el costo de los objetos en bucket, por ejemplo información para mover un objeto de standard IA a glacier.
	- [ ] **Data protection metrics:** En este caso como lo dice su nombre es información de la seguridad de nuestros objetos .
	- [ ] **Access Management metrics:** Nos provee información de los dueños de los objetos dentro de los buckets .
	- [ ] **Event metrics:** Como lo dice su nombre nos da información de los eventos que suceden en tu bucket.
	- [ ] **Performance metrics:** La velocidad de transferencia de nuestro bucket.
	- [ ] **Activity metrics**: Nos provee información de cuánta información es requerida de nuestro bucket.
	- [ ] **Detailed Status Code metrics**: Nos da información del estatus de los http request

☠️ La Trampa (Exam Hint):

Ojo con los costos: Las métricas de Actividad y Códigos de Estado HTTP pertenecen al nivel Advanced (de paga) y retienen datos por 15 meses. El nivel gratis solo retiene 14 días