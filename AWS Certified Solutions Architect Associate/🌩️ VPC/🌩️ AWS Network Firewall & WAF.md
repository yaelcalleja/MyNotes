- **AWS Network Firewall (El Guardián de la VPC):**
    
    - Protege toda la red a nivel de Capa 3 a Capa 7 del modelo OSI.
        
    - Soporta inspección profunda de paquetes (Deep Packet Inspection), prevención de intrusiones (IPS) y filtrado de tráfico por dominios.
        
    - **Arquitectura:** Se despliega como un _VPC Endpoint_. Para que funcione, **debes modificar tus Route Tables** para obligar a que el tráfico pase por este endpoint antes de salir a internet o antes de entrar a tus subredes.
        
- **La Batalla de los Firewalls (Guía rápida para el examen):**
    

|**Servicio**|**Nivel de Acción**|**Caso de Uso Principal**|
|---|---|---|
|**Security Groups**|Instancia (ENI)|Reglas de ALLOW (IPs/Puertos) atadas a una EC2. Stateful.|
|**NACLs**|Subnet|Bloqueo (DENY) de IPs específicas a nivel subred. Stateless.|
|**AWS WAF**|Capa 7 (Web)|Proteger aplicaciones web de SQLi, XSS, bots. Se atacha a ALB, CloudFront o API Gateway.|
|**Network Firewall**|Toda la VPC|Inspección de tráfico saliente/entrante, IPS/IDS, listas blancas de dominios (ej. "solo salir a github.com").|

---
🔗 **Fuentes**
- [AWS Network Firewall FAQs](https://aws.amazon.com/network-firewall/faqs/)
- [AWS WAF (Developer Guide)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html)
