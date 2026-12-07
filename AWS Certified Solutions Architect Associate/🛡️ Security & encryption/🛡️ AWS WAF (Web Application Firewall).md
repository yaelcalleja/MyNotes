- **¿Qué es?** Es tu "cadenero" de Capa 7 (HTTP/HTTPS). Protege tus aplicaciones web contra ataques comunes y exploits malignos.
    
- **¿Cómo lo hace?** Abre el paquete HTTP y revisa las cabeceras (headers), la URI (URL) y el cuerpo (body). Si ve código raro, bloquea la petición y devuelve un error HTTP 403 (Forbidden).
    
- **Ataques que mitiga (Clásicos de examen):**
    
    - **SQL Injection (SQLi):** Cuando intentan meter código de base de datos en tus formularios (ej. `DROP TABLE`).
        
    - **Cross-Site Scripting (XSS):** Cuando intentan inyectar scripts maliciosos (ej. `<script>`).
        
- **Control de Acceso (Web ACLs):**
    
    - Puedes crear reglas basadas en **IPs** (IP Sets).
        
    - Reglas por país o geografía (**Geo-Match**).
        
    - Reglas por límite de peticiones (**Rate-based rules** para mitigar fuerza bruta o ataques DDoS de capa 7).
        
    - Su capacidad se mide en **WCUs (Web ACL Capacity Units)**. No es infinito, cada regla cuesta "puntos" WCU.
        

### 🔌 Integraciones (¡Súper importante!)

- **SÍ SE PUEDE conectar a:**
    
    - **Application Load Balancer (ALB)** (WAF Regional).
        
    - **API Gateway** (solo REST APIs; el WAF siempre es Regional, en la misma región que la API).
        
    - **CloudFront** (WAF Global - _Best Practice para bloquear tráfico en el Edge y ahorrar costos_).
        
    - **AppSync y Cognito**.
        
- **🚫 NO es compatible con:**
    
    - **Network Load Balancer (NLB)**: Porque el NLB es Capa 4 (TCP/UDP) y el WAF opera en Capa 7.
        
    - _Hack de arquitectura:_ Si tienes un NLB y necesitas WAF, pones el NLB apuntando a un ALB, y le asocias el WAF al ALB.

---
🔗 **Fuentes**
- [AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html)
- [Use AWS WAF to protect your REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-aws-waf.html)
- [Associating or disassociating protection with an AWS resource](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-associating-aws-resource.html)
