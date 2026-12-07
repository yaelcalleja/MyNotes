- **¿Qué es?** Es tu auditor interno automatizado. Busca vulnerabilidades de software y exposiciones de red no intencionadas (CVEs).
    
- **El trío de oro (los 3 que escanea y los que pregunta el examen):**
    
    - Instancias **EC2** (busca vulnerabilidades dentro del sistema operativo).
        
    - Imágenes de contenedores en **ECR** (Elastic Container Registry).
        
    - Funciones **Lambda** (analiza el código y las dependencias).
        
    - _Extra:_ ahora también escanea **repositorios de código** (GitHub/GitLab) con _Code Security_, pero para el examen piensa en el trío.
        
- **La magia de la V2 (Continúo y Automatizado):**
    
    - ¡Olvídate de programar escaneos manuales o con cron jobs! En cuanto Inspector V2 se activa, el escaneo es **continuo**. Si despliegas una nueva EC2, haces un `push` a ECR o sale una nueva vulnerabilidad mundial (Zero-Day), Inspector escanea automáticamente.
        
- **¿Cómo funciona por debajo? (Claves de examen):**
    
    - **EC2:** El modo clásico (agent-based) depende de que la instancia tenga instalado y corriendo el **SSM Agent** (Systems Manager Agent). Ahora también hay escaneo **agentless** (usa snapshots de EBS) y las cuentas nuevas arrancan en modo **hybrid** (los dos).
        
    - **ECR:** Integración nativa. Escanea las imágenes automáticamente al hacer `push` al repositorio.
        
- **Riesgo Priorizado:** Inspector no solo te avienta una lista de errores; te da un "Inspector Risk Score" que evalúa si la vulnerabilidad es explotable desde internet para que sepas qué parchar primero.

---
🔗 **Fuentes**
- [What is Amazon Inspector?](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)
- [Scanning Amazon EC2 instances with Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/scanning-ec2.html)
- [Amazon Inspector FAQs](https://aws.amazon.com/inspector/faqs/)
