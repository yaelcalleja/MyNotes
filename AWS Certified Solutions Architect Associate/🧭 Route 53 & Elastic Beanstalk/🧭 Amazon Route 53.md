> 💡 Concepto: El "Cadenero VIP" de tu arquitectura o la Torre de Control Global. Es un servicio de DNS (Domain Name System) y registro de dominios altamente disponible. Traduce nombres legibles (https://www.google.com/search?q=yael-cybersec.com) a direcciones IP. Es el **ÚNICO** servicio de todo AWS que tiene un SLA (Acuerdo de Nivel de Servicio) del **100% de disponibilidad**.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Simple:** "Tómbola a ciegas". Reparte IPs sin revisar si el servidor está vivo. No tiene Health Checks.
	- [ ] **Weighted:** "A/B Testing". Divide el tráfico por porcentajes (Ej. 80% a la versión vieja, 20% a la versión nueva).
	- [ ] **Latency:** "El Veloz". Manda al usuario a la región de AWS que le dé el menor tiempo de respuesta (ping).
	- [ ] **Failover:** "Disaster Recovery". Arquitectura Activo/Pasivo. Si el servidor principal muere, cambia todo el tráfico al de respaldo (o a una página de error en S3).
	- [ ] **Geolocation:** "Frontera Digital". Decide a dónde mandarte basado en tu país o continente (ideal para cumplimiento de leyes de datos o bloqueos regionales).

☠️ La Trampa (Exam Hint):

- **CNAME:** Solo apunta un nombre a otro nombre (`www.google.com` a `google.com`). **NO** funciona en la raíz del dominio (el "Zone Apex", o sea `tudominio.com` sin el www).
- **ALIAS (El ganador):** Es exclusivo de AWS. Apunta un dominio directamente a un recurso de AWS (como un Load Balancer, CloudFront o S3). **SÍ** funciona en la raíz del dominio, es más rápido y AWS no te cobra por esas consultas. ¡Siempre elige Alias si apuntas a recursos de Amazon!

---
🔗 **Fuentes**
- [Amazon Route 53 Service Level Agreement](https://aws.amazon.com/route53/sla/)
- [Choosing between alias and non-alias records](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html)
- [Choosing a routing policy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)
