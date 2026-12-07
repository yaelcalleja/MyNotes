---
tags:
  - Cost-optimization
  - Reliability
  - Operational-excellence
  - Performance-Efficencie
  - security
  - Sustentability
aliases:
  - Well Architected Framework
creada: 2026-10-30
---
# AWS Well-Architected Framework

## ¿Qué es?

- Es una guía de **mejores prácticas** (no es un servicio técnico que instalas, es una metodología) para diseñar y operar sistemas seguros, de alto rendimiento, resilientes y eficientes en AWS.
    

## Los 6 Principios Generales de Diseño (El "Mindset" de la Nube)

- **Stop guessing your capacity needs:** No adivines cuánta RAM/CPU vas a ocupar. Si compras de más, tiras dinero; si compras de menos, se cae la app. Usa **Auto Scaling**.
    
- **Test systems at production scale:** En la nube puedes clonar tu entorno de producción con **CloudFormation**, hacerle pruebas de estrés brutales, y luego destruirlo pagando solo por las horas que estuvo prendido.
    
- **Automate to make architectural experimentation easier:** Automatiza todo para poder probar cosas nuevas sin miedo a romper nada manualmente.
    
- **Allow for evolutionary architectures:** Diseña pensando en que tu arquitectura va a cambiar y evolucionar rápido, no como un monolito estático de hace 10 años.
    
- **Drive architectures using data:** No diseñes por "corazonadas". Usa métricas y logs reales para decidir cambios en tu infraestructura.
    
- **Improve through game days:** Haz simulacros de desastres en producción (tipo **Chaos Engineering**: apaga instancias a propósito) para ver cómo responden tu sistema y tu equipo antes de que pase una tragedia real.
    

## Los 6 Pilares del Framework (¡Fijo vienen en el examen!)

### 1. Operational Excellence (Excelencia Operativa)

- **El mantra:** "Hacer que las cosas funcionen bien en el día a día y mejorar los procesos".
    
- **Infraestructura como Código (IaC):** Todo documentado y desplegado en código (**CloudFormation** / Terraform). Cero meter mano por SSH a lo loco.
    
- **Cambios pequeños, frecuentes y reversibles:** Usar CI/CD para que si un _deploy_ sale mal, puedas hacer **rollback** en minutos sin sudar frío.
    
- **Aprender de los fallos:** Cuando algo explota, se hace un _post-mortem_ (sin buscar culpables) para automatizar la solución y que no vuelva a pasar.
    
- **Observabilidad:** Monitorear todo para anticipar fallos antes de que el usuario se queje.
    

### 2. Security (Seguridad)

- **El mantra:** "Paranoia saludable en todas las capas y proteger los datos".
    
- **Principio de mínimo privilegio (Least Privilege):** Con **IAM**, dale a cada usuario o servicio _únicamente_ los permisos exactos que necesita para trabajar, ni uno más.
    
- **Trazabilidad:** Saber quién hizo qué y cuándo (**CloudTrail** es el chismoso que anota todas las llamadas a la API).
    
- **Defensa en profundidad (Seguridad en capas):** No confíes en una sola barrera; protege desde el borde hasta la instancia (**WAF**, **Shield**, **NACLs**, **Security Groups**).
    
- **Proteger datos en tránsito y en reposo:** Encriptar todo con SSL/TLS y **KMS**.
    
- **Automatizar la seguridad:** Que las respuestas a incidentes sean automáticas, sin esperar a que un humano lea un correo de alerta.
    

### 3. Reliability (Fiabilidad)

- **El mantra:** "Si algo se muere, que el sistema sobreviva y se cure solo".
    
- **Auto-healing (Autorecuperación):** Si una instancia falla, el sistema la detecta, la mata y levanta una nueva automáticamente.
    
- **Alta Disponibilidad (Multi-AZ):** Repartir tus recursos en varias Zonas de Disponibilidad para eliminar cualquier **Single Point of Failure** (Punto Único de Fallo).
    
- **Escalar horizontalmente:** En vez de comprar un servidor monstruoso (_Vertical Scaling_), pon muchos servidores pequeños detrás de un **Load Balancer** con **Auto Scaling** para absorber picos de demanda.
    
- **Disaster Recovery (DR) y Backups:** Tener planes probados de respaldo y recuperación ante desastres (RTO y RPO).
    

### 4. Performance Efficiency (Eficiencia del Rendimiento)

- **El mantra:** "Usar la tecnología más moderna y rápida para que la app vuele".
    
- **Right-sizing (Enfoque técnico):** Elegir los tipos y tamaños correctos de recursos según la carga de trabajo (CPU, RAM, IOPS de disco o red).
    
- **Serverless y Servicios Administrados:** Dejar que AWS administre la talacha pesada (ej. usar **Lambda**, **Aurora**, **DynamoDB**) en lugar de administrar servidores tú mismo.
    
- **Ir global en minutos:** Acercar tu aplicación al usuario final usando **CloudFront** (CDN) y múltiples Regiones para bajar la **latencia**.
    
- **Democratizar tecnologías avanzadas:** Usar servicios listos de Machine Learning o bases de datos especializadas con un par de clics sin necesitar un doctorado.
    

### 5. Cost Optimization (Optimización de Costos)

- **El mantra:** "Cuidar la billetera: pagar el menor precio posible por lo que realmente usas".
    
- **Pay-as-you-go (Pago por uso):** Apagar entornos de desarrollo/testing cuando nadie los usa y escalar hacia abajo (_Scale-in_) cuando baja el tráfico.
    
- **Elegir el modelo de precios correcto:**
    
    - **Spot Instances:** Para cargas que pueden interrumpirse (hasta 90% de descuento).
        
    - **Reserved Instances / Savings Plans:** Para cargas constantes y predecibles a 1 o 3 años.
        
- **Right-sizing (Enfoque financiero):** No pagar por una instancia gigante si una mediana hace el mismo trabajo.
    
- **Visibilidad de gastos:** Usar **AWS Cost Explorer**, **Budgets** y _Cost Allocation Tags_ (etiquetas) para saber qué departamento o proyecto está gastando de más.
    

### 6. Sustainability (Sostenibilidad)

- **El mantra:** "Hacer más con menos energía (ser ecológicos optimizando el hardware)".
    
- **Maximizar la utilización:** Es mejor tener 2 servidores trabajando al 80% de su capacidad que 10 servidores ociosos al 15% gastando electricidad a lo tonto.
    
- **Hardware eficiente:** Usar procesadores **AWS Graviton** (basados en ARM), que dan mejor rendimiento por cada watt de energía consumido.
    
- **Limpieza de datos (Data Lifecycle):** No guardes basura digital por siempre; usa políticas de ciclo de vida en **S3** para mover archivos viejos a **Glacier** o borrarlos si ya no sirven.
    

## Herramientas Clave (¡Ojo con confundirlas!)

- **AWS Well-Architected Tool:**
    
    - Es una herramienta **GRATUITA** en la consola de AWS.
        
    - Funciona como un **cuestionario manual**: tú seleccionas tu carga de trabajo, respondes preguntas sobre los 6 pilares y te devuelve un reporte con mejoras recomendadas y alertas de riesgo alto (**HRIs**) o medio (**MRIs**).
        
- **⚠️ Trampa de Examen (Well-Architected Tool vs. Trusted Advisor):**
    
    - **Well-Architected Tool** = Cuestionario que **tú** llenas manualmente para evaluar el diseño de tu arquitectura.
        
    - **AWS Trusted Advisor** = Herramienta **automatizada** que escanea tu cuenta de AWS sola y te da alertas en tiempo real (ej. "Tienes un Security Group con el puerto 22 abierto al mundo" o "Tienes un volumen EBS sin usar").