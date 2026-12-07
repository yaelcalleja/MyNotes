- **¿Qué es?** Servicio para ejecutar miles de trabajos de computación por lotes de forma eficiente. Todo corre sobre **Docker** en instancias EC2 (On-Demand o Spot) o en **Fargate**.
    
- **Fully Managed:** Tú no levantas los servidores a mano. Tú avientas los trabajos a un _Queue_ (cola) y Batch calcula cuántas instancias EC2 levantar, de qué tamaño, y las apaga cuando termina.
    
- **🔥 Clave de Examen - Batch vs Lambda:**
    
    - **Lambda:** Tiene un límite de tiempo estricto de **30 minutos** (antes 15; el examen todavía puede decir 15). Solo soporta ciertos lenguajes de forma nativa.
        
    - **Batch:** **No tiene límite de tiempo**. Puede correr por horas o días. Soporta cualquier lenguaje o script siempre y cuando lo metas en un contenedor de Docker.
        
- **🔥 Clave de Examen - Optimización de Costos:** Para trabajos que son _interrumpibles_ (como renderizado de video o análisis de datos masivos), configura tu _Compute Environment_ en Batch para usar **Spot Instances**. Te ahorras hasta un 90% del costo y Batch maneja los reintentos automáticamente si te quitan la instancia.

---
🔗 **Fuentes**
- [What is AWS Batch?](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html)
- [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)
