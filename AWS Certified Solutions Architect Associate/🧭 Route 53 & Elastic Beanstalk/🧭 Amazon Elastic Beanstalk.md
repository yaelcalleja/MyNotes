> 💡 Concepto: El "Piloto Automático" o el "Armador de Arquitecturas". Es un servicio **PaaS** (Platform as a Service) centrado en el desarrollador. Solo subes tu código y AWS provisiona toda la infraestructura (EC2, ASG, ELB, RDS) por ti.

- 🌍 **Alcance (Scope)**
	- [x] 📍 **Regional:** Tu entorno de Beanstalk vive en una región específica.
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **PaaS (Platform as a Service):** La palabra clave definitiva.
	- [ ] **Developer Focused:** Si la pregunta dice "los desarrolladores no quieren administrar servidores", la respuesta es EB.
	- [ ] **Upload code only:** Solo te preocupas por la aplicación, AWS maneja el aprovisionamiento.
	- [ ] **Full Control:** A diferencia de otros servicios cerrados, en EB **sí** conservas el control total de las instancias EC2 subyacentes.
	- [ ] **Worker Environment:** Para tareas pesadas en segundo plano: un daemon en cada instancia lee los mensajes de una cola **SQS** (separas el web tier del worker tier).
	- [ ] **Deployment policies:** All at once, Rolling, Rolling with additional batch, **Immutable** (instancias nuevas, rollback fácil) y Traffic splitting. Para **Blue/Green** creas otro entorno y haces **swap de las URLs (CNAME)**.

☠️ La Trampa (Exam Hint):

**El precio.**

Te van a preguntar cuánto cuesta Elastic Beanstalk.

**Respuesta:**

Elastic Beanstalk es

**100% GRATIS**

. Solo pagas por los recursos que crea por debajo (las EC2, el Load Balancer, la base de datos).

El servicio de "armado" no tiene costo extra.

---
🔗 **Fuentes**
- [AWS Elastic Beanstalk Pricing](https://aws.amazon.com/elasticbeanstalk/pricing/)
- [Elastic Beanstalk worker environments](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-tiers.html)
- [Deployment policies and settings](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.rolling-version-deploy.html)
- [Blue/Green deployments with Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.CNAMESwap.html)
