> 💡 Concepto: Funcionalidades de CloudWatch (métricas y logs) para tus contenedores, funciones lambda, dentro de AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The agent -** Tanto en **EKS** como en **kubernetes**, CloudWatch usará CloudWatch Agent pero en una versión de contenedor, para descubrir los contenedores.
	- [ ] **A metric for a serverless service -** Podemos conocer el consumo y/o problemas de nuestras funciones/apps **Lambda** gracias a **Lambda Insights**. Los usos comunes son recolectar información métricas del sistema como consumo de CPU, memoria y networking, recolectar información de diagnóstico como los cold starts.
	- [ ] **The wanted paper - CloudWatch Contributor Insights** analiza datos de los logs de tu red, esto te ayuda a encontrar por ejemplo alguna URL que dé muchos errores o ciertos usuarios que crean tráfico anómalo para crear un dashboard de los usuarios problemáticos como cartel de wanted en one piece.
	- [ ] **The final piece -** Con **Application Insights** puedes crear dashboards que muestren problemas potenciales en tu aplicación a monitorear. Tu app necesita estar corriendo en una instancia EC2 con ciertas tecnologías específicas (Java, .NET, Microsoft IIS Web Server, databases, etc) y puedes estar usando otros recursos de AWS como EBS, RDS, Lambda, etc. Y con ayuda de SageMaker te creará tus dashboards

☠️ La Trampa (Exam Hint):

- **¿Quién es el que más...? -** "Encontrar las URLs que generan más errores" o "las IPs que más tráfico mandan" (top-N) → **Contributor Insights**.
- **Contenedores -** Métricas y logs de clústeres **EKS / Kubernetes** (también en **Fargate**) → **Container Insights**. Funciones Lambda → **Lambda Insights**. No los confundas con **CloudWatch Logs Insights**, que es para hacer queries a los logs.

---
🔗 **Fuentes**
- [Use Contributor Insights to analyze high-cardinality data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html)
- [Container Insights for Amazon EKS](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContainerInsights.html)
