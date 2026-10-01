- **¿Qué es?** Es tu auditor interno automatizado. Busca vulnerabilidades de software y exposiciones de red no intencionadas (CVEs).
    
- **El trío de oro (Exclusivo para estos 3 servicios):**
    
    - Instancias **EC2** (busca vulnerabilidades dentro del sistema operativo).
        
    - Imágenes de contenedores en **ECR** (Elastic Container Registry).
        
    - Funciones **Lambda** (analiza el código y las dependencias).
        
- **La magia de la V2 (Continúo y Automatizado):**
    
    - ¡Olvídate de programar escaneos manuales o con cron jobs! En cuanto Inspector V2 se activa, el escaneo es **continuo**. Si despliegas una nueva EC2, haces un `push` a ECR o sale una nueva vulnerabilidad mundial (Zero-Day), Inspector escanea automáticamente.
        
- **¿Cómo funciona por debajo? (Claves de examen):**
    
    - **EC2:** Depende 100% de que la instancia tenga instalado y corriendo el **SSM Agent** (Systems Manager Agent).
        
    - **ECR:** Integración nativa. Escanea las imágenes automáticamente al hacer `push` al repositorio.
        
- **Riesgo Priorizado:** Inspector no solo te avienta una lista de errores; te da un "Inspector Risk Score" que evalúa si la vulnerabilidad es explotable desde internet para que sepas qué parchar primero.