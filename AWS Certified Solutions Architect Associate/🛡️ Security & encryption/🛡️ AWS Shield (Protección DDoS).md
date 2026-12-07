- **¿Qué es?** Es tu escudo nativo contra ataques de Denegación de Servicio Distribuido (DDoS). Protege tu infraestructura de ser inundada por tráfico basura.
    

### 🥉 AWS Shield Standard (El Gratuito)

- **Costo:** $0. Ya viene activado por default para **todos** los clientes de AWS. No tienes que hacer nada.
    
- **Protección:** Mitiga ataques comunes de **Capa 3 y Capa 4** (ej. _TCP SYN floods_, ataques de reflexión UDP).
    
- **El truco:** Si un ataque logra pasar o te obliga a escalar (Auto Scaling), **tú pagas** los recursos extra que se levanten.
    

### 🏆 AWS Shield Advanced (El Premium)

- **Costo:** **$3,000 USD mensuales** con **compromiso de 1 año** (tarifa plana para toda tu Organización de AWS, no por cuenta).
    
- **Protección Integrada:** Se ancla directamente a recursos específicos: **EC2, ELB, CloudFront, Route 53 y AWS Global Accelerator**.
    
- **Los 3 Superpoderes del examen:**
    
    1. **DDoS Cost Protection:** AWS te reembolsa el dinero si un ataque DDoS hizo que tu infraestructura escalara y gastaras de más.
        
    2. **AWS WAF Incluido:** Te regalan el uso de WAF para protegerte en **Capa 7** (HTTP/HTTPS) sin pagar por web ACLs, reglas ni requests (hasta 1,500 WCUs; extras como Bot Control o CAPTCHA sí se cobran).
        
    3. **Shield Response Team (SRT):** Tienes acceso 24/7 a un equipo de ingenieros de élite de AWS para que te ayuden a mitigar ataques súper complejos en tiempo real.

---
🔗 **Fuentes**
- [AWS Shield Advanced overview](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary.html)
- [List of AWS resources that AWS Shield Advanced protects](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-protected-resources.html)
- [AWS Shield pricing](https://aws.amazon.com/shield/pricing/)
