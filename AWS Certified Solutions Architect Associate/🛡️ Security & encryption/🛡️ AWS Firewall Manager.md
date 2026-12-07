- **¿Qué es?** Es un panel de control centralizado para administrar políticas de seguridad en **múltiples cuentas**.
    
- **Regla de Oro (Examen):** Depende **100% de AWS Organizations**. Si tus cuentas no están en una Organización, Firewall Manager no sirve. (Y además necesita **AWS Config** habilitado en las cuentas).
    
- **Servicios que centraliza:**
    
    - **AWS WAF** (Desplegar reglas a todos los ALBs, API Gateways o CloudFronts de la empresa).
        
    - **AWS Shield Advanced** (Proteger recursos críticos en todas las cuentas).
        
    - **Security Groups (VPC)** (Ej. Forzar que ninguna instancia en ninguna cuenta tenga el puerto 22 o 3389 abierto al mundo).
        
    - **AWS Network Firewall** (Reglas a nivel de VPC).
        
    - **Amazon Route 53 Resolver DNS Firewall** (Bloquear dominios maliciosos).
        
- **Compliance y Auto-Remediación:**
    
    - Si un desarrollador crea un recurso nuevo (ej. un nuevo ALB), Firewall Manager le aplica las reglas de seguridad automáticamente.
        
    - Si alguien rompe una política (ej. abre un puerto prohibido), puede simplemente **alertar** o **auto-remediar** (borrar la regla insegura automáticamente).

---
🔗 **Fuentes**
- [AWS Firewall Manager](https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html)
- [AWS Firewall Manager prerequisites](https://docs.aws.amazon.com/waf/latest/developerguide/fms-prereq.html)
