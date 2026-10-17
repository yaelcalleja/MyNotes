- **¿Qué es?** Servicio para ejecutar miles de trabajos de computación por lotes de forma eficiente. Todo corre sobre **Docker** en instancias EC2.
    
- **Fully Managed:** Tú no levantas los servidores a mano. Tú avientas los trabajos a un _Queue_ (cola) y Batch calcula cuántas instancias EC2 levantar, de qué tamaño, y las apaga cuando termina.
    
- **🔥 Clave de Examen - Batch vs Lambda:**
    
    - **Lambda:** Tiene un límite de tiempo estricto de **15 minutos**. Solo soporta ciertos lenguajes de forma nativa.
        
    - **Batch:** **No tiene límite de tiempo**. Puede correr por horas o días. Soporta cualquier lenguaje o script siempre y cuando lo metas en un contenedor de Docker.
        
- **🔥 Clave de Examen - Optimización de Costos:** Para trabajos que son _interrumpibles_ (como renderizado de video o análisis de datos masivos), configura tu _Compute Environment_ en Batch para usar **Spot Instances**. Te ahorras hasta un 90% del costo y Batch maneja los reintentos automáticamente si te quitan la instancia.