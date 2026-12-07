- **El Principio Clave (Defensa en Profundidad):** Mitigar el ataque lo más lejos posible de tu backend, allá afuera en el **Edge** (los puntos de presencia de AWS).
    
- **La Primera Línea de Defensa (Red - Capas 3 y 4):**
    
    - **CloudFront y Global Accelerator:** Absorben ataques masivos de infraestructura. Traen **Shield Standard** integrado para aguantar madrazos como inundaciones UDP/TCP.
        
    - **Route 53:** Es tu DNS global. Escala automáticamente para absorber ataques DDoS a nivel de resolución de nombres.
        
- **La Segunda Línea de Defensa (Aplicación - Capa 7):**
    
    - **AWS WAF:** El cadenero. Se lo instalas a **CloudFront** para frenar ataques HTTP (SQLi, XSS) a nivel global, o a tu **ALB / API Gateway** a nivel regional.
        
    - _Regla de sangre para el examen:_ **NO** le puedes poner WAF a Route 53 ni a Global Accelerator (esos operan en capas inferiores).
        
- **La Tercera Línea de Defensa (Resiliencia Backend):**
    
    - **Auto Scaling Groups (ASG):** Tu plan de emergencia. Si el tráfico sobrepasa los escudos, el ASG levanta más instancias **EC2** para absorber el golpe y mantener la app viva.
        
    - **Application Load Balancer (ALB):** Reparte ese tráfico entre tus instancias para que ninguna colapse sola.

---
🔗 **Fuentes**
- [AWS WAF (recursos que puede proteger)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html)
- [List of AWS resources that AWS Shield Advanced protects](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-protected-resources.html)
