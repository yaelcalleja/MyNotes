---
tags:
  - arquitectura
  - Cost-optimization
  - Performance-Efficencie
  - security
  - Fault-tolerance
  - Service-Limits
aliases:
  - AWS Trusted Advisor
creada: 2026-10-30
---
# AWS Trusted Advisor

## ¿Qué es?

- Es un **escáner automatizado** de alto nivel que analiza tu cuenta de AWS y te da recomendaciones en tiempo real siguiendo las mejores prácticas.
    
- No necesitas instalar agentes ni configurar nada interno; él solito revisa tu cuenta.
    

## Las 6 Categorías que evalúa (¡Ojo: NO son los 6 pilares!)

- **1. Cost Optimization (Optimización de Costos):**
    
    - Busca dónde estás tirando dinero a la basura.
        
    - _Ejemplos:_ Instancias EC2 con baja utilización (ociosas), volúmenes **EBS** sin usar (desconectados), **Elastic IPs** reservadas pero no asociadas a ninguna instancia, Load Balancers sin tráfico.
        
- **2. Performance (Rendimiento):**
    
    - Revisa si tus recursos están sufriendo cuellos de botella.
        
    - _Ejemplos:_ Instancias EC2 con el CPU al tope constantemente, límites de _throughput_ altos en EBS, optimización de caché en **CloudFront**.
        
- **3. Security (Seguridad):**
    
    - El guardia que te regaña si dejas puertas abiertas.
        
    - _Ejemplos:_ Cuenta **Root sin MFA**, buckets de **S3 públicos**, **Security Groups** con puertos peligrosos abiertos a todo el mundo (`0.0.0.0/0`, como el puerto 22 SSH o 3389 RDP), claves de IAM que no se han rotado.
        
- **4. Fault Tolerance (Tolerancia a Fallos):**
    
    - Revisa la redundancia y capacidad de supervivencia (equivale a _Reliability_).
        
    - _Ejemplos:_ Bases de datos **RDS sin Multi-AZ**, volúmenes EBS que no tienen **Snapshots** (backups) recientes, **Auto Scaling Groups** desplegados en una sola Zona de Disponibilidad.
        
- **5. Service Limits / Service Quotas (Límites de Servicio):**
    
    - **¡Fijo de examen!** Te avisa cuando estás consumiendo **más del 80%** de la cuota máxima permitida de un servicio en una región (ej. tienes 17 de 20 VPCs permitidas, o estás por llegar al límite de instancias EC2 simultáneas).
        
    - _Nota:_ Si llegas al límite, puedes pedir un aumento en la consola de **Service Quotas**.
        
- **6. Operational Excellence:** La categoría más nueva. Revisa buenas prácticas de operación (ej. logging activado, configuración de recursos).
        

## El Secreto del Examen: Los Support Plans (Planes de Soporte)

En el examen SIEMPRE te van a preguntar por qué un usuario no puede ver todos los checks o no puede automatizar Trusted Advisor. Todo depende de cuánto pagues de soporte:

- **Basic & Developer Support Plan (Los baratos/gratis):**
    
    - Solo tienes acceso a los **Core Checks** (Checks básicos):
        
        - S3 Bucket Permissions (buckets públicos).
            
        - Security Groups (puertos específicos sin restricción).
            
        - AWS STS global endpoint usage (antes aquí estaba _IAM Use_).
            
        - MFA on Root Account.
            
        - EBS Public Snapshots y RDS Public Snapshots.
            
        - **Service Limits** (todos los límites de servicio).
            
    - **NO** tienes acceso a la API ni a automatizaciones completas.
        
- **Business, Enterprise On-Ramp & Enterprise Support Plan (Los Pro):** (Ojo: desde el 1 ene 2027 Developer, Business y Enterprise On-Ramp se descontinúan y pasan a **Business Support+**).
    
    - Desbloquean **TODOS los checks** completos de las 5 categorías (**Full Checks**).
        
    - Te dan notificaciones semanales por email.
        
    - **Acceso programático a AWS Support API:** Te permite refrescar checks por código y conectar Trusted Advisor con **Amazon EventBridge** para disparar funciones **Lambda** automáticas cuando algo sale en rojo.
        

## ⚠️ Trampas de Examen (No confundir servicios)

- **Trusted Advisor vs. AWS Config:**
    
    - **Trusted Advisor:** Tiene checks **fijos predefinidos por AWS** a nivel cuenta (no puedes inventar tus propios checks desde cero).
        
    - **AWS Config:** Audita el historial de cambios y el **compliance** de tus recursos. Aquí **SÍ puedes crear reglas personalizadas (Custom Rules)** (ej. "verificar que todas las EC2 sean `t3.micro`" o "que tengan el tag `Production`").
        
- **Trusted Advisor vs. Cost Explorer:**
    
    - **Trusted Advisor** detecta el **recurso técnico ocioso** (ej. un EBS desconectado o una EC2 al 2% de CPU) para que lo borres o achiques.
        
    - **Cost Explorer** te muestra gráficas financieras del **dinero gastado** en el tiempo y hace pronósticos (_forecasting_) de tu factura.

---
🔗 **Fuentes**
- [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [AWS Trusted Advisor check reference](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-check-reference.html)
- [Service limits (Trusted Advisor)](https://docs.aws.amazon.com/awssupport/latest/user/service-limits.html)
