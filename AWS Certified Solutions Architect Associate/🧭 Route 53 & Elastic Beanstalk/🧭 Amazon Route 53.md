> 💡 Concepto: El "Cadenero VIP" de tu arquitectura o la Torre de Control Global. Es un servicio de DNS (Domain Name System) y registro de dominios altamente disponible. Traduce nombres legibles (`yael-cybersec.com`) a direcciones IP. Es el **ÚNICO** servicio de todo AWS que tiene un SLA (Acuerdo de Nivel de Servicio) del **100% de disponibilidad**.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Simple:** "Tómbola a ciegas". Reparte IPs sin revisar si el servidor está vivo. No tiene Health Checks.
	- [ ] **Weighted:** "A/B Testing". Divide el tráfico por porcentajes (Ej. 80% a la versión vieja, 20% a la versión nueva).
	- [ ] **Latency:** "El Veloz". Manda al usuario a la región de AWS que le dé el menor tiempo de respuesta (ping).
	- [ ] **Failover:** "Disaster Recovery". Arquitectura Activo/Pasivo. Si el servidor principal muere, cambia todo el tráfico al de respaldo (o a una página de error en S3).
	- [ ] **Geolocation:** "Frontera Digital". Decide a dónde mandarte basado en tu país o continente (ideal para cumplimiento de leyes de datos o bloqueos regionales).
	- [ ] **Geoproximity:** "El Imán". Te manda al recurso más cercano según la ubicación del user y del recurso, y con el **bias** (1 a 99 para agrandar, -1 a -99 para encoger) mueves más o menos tráfico hacia un recurso. Si el enunciado dice "shift traffic de una región a otra" → Geoproximity, no Geolocation.
	- [ ] **Multi-Value Answer:** "Simple con Health Checks". Responde hasta **8 records sanos** y quita los que fallan. Ojo: AWS dice que **NO** sustituye a un Load Balancer.
	- [ ] **Health Checks:** El motor del Failover. Hay de 4 sabores: endpoint público, endpoint privado (desde una health check source dentro de tu VPC, sin exponer nada a internet), **calculated** (vigila otros health checks, ej. "avísame si quedan menos de 2 servers sanos") y los que vigilan una **CloudWatch Alarm**.
	- [ ] **Private Hosted Zone:** DNS interno que solo resuelve dentro de las VPCs que le asocias (ej. `db.empresa.internal`). Necesita `enableDnsHostnames` y `enableDnsSupport` en `true` en la VPC.

☠️ La Trampa (Exam Hint):

- **CNAME:** Solo apunta un nombre a otro nombre (`www.google.com` a `google.com`). **NO** funciona en la raíz del dominio (el "Zone Apex", o sea `tudominio.com` sin el www).
- **ALIAS (El ganador):** Es exclusivo de AWS. Apunta un dominio directamente a un recurso de AWS (como un Load Balancer, CloudFront o S3). **SÍ** funciona en la raíz del dominio, es más rápido y AWS no te cobra por esas consultas. ¡Siempre elige Alias si apuntas a recursos de Amazon!
- **DNS híbrido (on-prem ↔ AWS) = Route 53 Resolver Endpoints (ahora "VPC Resolver") -** **Inbound** = on-premises pregunta nombres de tu VPC. **Outbound** = tu VPC pregunta nombres del data center (con forwarding rules). Viajan por Direct Connect o VPN. Truco: la dirección es desde el punto de vista de la VPC.

---
🔗 **Fuentes**
- [Amazon Route 53 Service Level Agreement](https://aws.amazon.com/route53/sla/)
- [Choosing between alias and non-alias records](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html)
- [Choosing a routing policy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)
- [Geoproximity routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html)
- [Multivalue answer routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-multivalue.html)
- [Types of Amazon Route 53 health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-types.html)
- [Working with private hosted zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-private.html)
- [Considerations when working with a private hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html)
- [What is Route 53 VPC Resolver?](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html)
- [Global services (AWS Fault Isolation Boundaries)](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html)
