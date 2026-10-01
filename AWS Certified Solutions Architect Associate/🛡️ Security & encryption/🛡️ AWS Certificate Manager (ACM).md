- **¿Qué hace?** Te da y gestiona certificados **TLS/SSL** para cifrar el tráfico en tránsito (tu clásico HTTPS).
    
- **Certificados Públicos:** Son **100% gratuitos** y gestionados por AWS.
    
- **Certificados Privados:** También los soporta (pero usan tu propia CA privada y esos sí cuestan).
    

### 🔄 Ciclo de Vida y Validación (¡Clave para el examen!)

- **Proceso de creación:** Defines el dominio (exacto como `yael.com` o con **wildcards** como `*.yael.com`), validas que eres el dueño y listo.
    
- **Métodos de Validación:**
    
    - **DNS (Best Practice):** Cero fricción. Agregas un registro CNAME y te olvidas. Permite la **renovación automática**.
        
    - **Email:** Un pobre diablo tiene que darle clic a un correo de validación cada año (nada recomendado para automatizar).
        
- **Tiempos de Renovación:** Los certificados de ACM duran **13 meses**. El servicio intenta renovarlos automáticamente **60 días antes** de que caduquen.
    

### 📥 Certificados Importados

- Si traes un certificado comprado en otro lado (GoDaddy, etc.), lo puedes subir a ACM.
    
- **El problema:** ACM **NO renueva** certificados importados. Si se vence, se cae producción.
    
- **La solución (Monitoreo):** Para que te avisen a tiempo, la arquitectura correcta es usar **Amazon EventBridge** para detectar que ya casi expira, y disparar una alerta por **SNS** a tu correo o Slack. (_AWS Config_ te sirve para auditoría/compliance, pero la alerta reactiva/proactiva es con EventBridge).
    

### 🔌 Integraciones (¿Dónde se pone el certificado?)

- **Application Load Balancer (ALB):**
    
    - El ALB hace el **SSL Offloading** (terminación SSL). El cliente se conecta cifrado al ALB, el ALB desencripta usando el cert de ACM, y manda el tráfico a tus instancias EC2 (este último tramo puede ir en texto plano sin broncas).
        
- **API Gateway (¡Típica trampa de examen!):**
    
    - **Edge-optimized (Global):** Como usa CloudFront por detrás, tu certificado **TIENE QUE ESTAR SÍ O SÍ en `us-east-1`** (N. Virginia), sin importar en qué región de AWS viva tu API.
        
    - **Regional:** Aquí sí, el certificado debe vivir exactamente en la **misma región** que tu API Gateway.