- **¿Qué es?**
    
    - Es el servicio que captura y registra la información del tráfico de red (IPs, puertos, bytes) que entra y sale de tus interfaces de red.
        
    - No captura el contenido del paquete (payload), solo los metadatos (origen, destino, puertos, si fue aceptado o rechazado).
        
- **Niveles de aplicación (De lo global a lo granular):** Puedes prender los Flow Logs a tres niveles:
    
    1. Nivel **VPC** (Captura todo, súper caro).
        
    2. Nivel **Subnet** (Captura todo en esa subred).
        
    3. Nivel **ENI - Elastic Network Interface** (El más granular, ideal para auditar una sola instancia EC2 o Base de Datos).
        
- **Filtros de captura:**
    
    - `ACCEPT`: Solo registra tráfico permitido.
        
    - `REJECT`: Solo registra tráfico bloqueado (ideal para auditar hackeos).
        
    - `ALL`: Registra absolutamente todo.
        
- **Destinos (¿A dónde mando este chisme?):**
    
    - **Amazon S3:** Ideal para almacenamiento a largo plazo y para usar **Amazon Athena** (para consultarlo con queries SQL).
        
    - **CloudWatch Logs:** Ideal para crear alarmas y métricas casi en tiempo real (los Flow Logs llegan con unos minutos de retraso, no son real-time).
        
    - **Kinesis Data Firehose:** Para mandarlo a herramientas de terceros (ej. Splunk, Datadog).
        
- **El Hack de Troubleshooting (De Examen):**
    
    - Si el tráfico entra pero la respuesta no sale -> El culpable es el **NACL** (Stateless, necesita regla de regreso explícita). El **Security Group** (Stateful) no es el problema porque sí recuerda la conexión.
        
- **Los "Puntos Ciegos" (Lo que NO se registra):**
    
    - Tráfico hacia el **DNS** de AWS.
        
    - Tráfico de **Instance Metadata** (`169.254.169.254`).
        
    - Tráfico DHCP.
        

---
🔗 **Fuentes**
- [Logging IP traffic using VPC Flow Logs - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
- [Flow logs basics - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-basics.html)
- [Flow log limitations - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html)
