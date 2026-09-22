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

- **Composite Alarms -** Una de los usos comunes de las alarmas es crear alarmas sobre alarmas, es decir una alarma sobre otras alarmas ya existente que con OR y AND te ayuden a recibir las alarmas solo en situaciones específicas (ej; Si una alarma me dice alto consumo de CPU y alto consumo de red, no notificar, pero si me dice alto consumo de CPU y bajo consumo de red, notificar). Esto vendrá en el exámen.