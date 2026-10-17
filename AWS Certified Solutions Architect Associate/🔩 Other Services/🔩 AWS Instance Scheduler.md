- **¿Qué es?** Ojo, no es un servicio base de AWS que encuentres en el menú principal. Es una **AWS Solutions Implementation**. Es una arquitectura prefabricada por AWS (un template de CloudFormation) que tú despliegas en tu cuenta.
    
- **El objetivo:** Apagar automáticamente tus instancias **EC2** y bases de datos **RDS** cuando los desarrolladores no están trabajando (noches y fines de semana) para no quemar presupuesto a lo tonto.
    
- **La arquitectura tras bambalinas:**
    
    - **DynamoDB:** Guarda la configuración de tus horarios (ej. "Prender 9 AM, Apagar 6 PM").
        
    - **EventBridge:** Actúa como el _cron_ que avisa que ya es hora.
        
    - **Lambda:** Es el ejecutor. Se despierta y manda la orden de apagar/prender.
        
- **🔥 Clave de Examen - Identificación:** El Scheduler sabe exactamente qué apagar usando **Tags**. Si tu máquina no tiene el Tag correcto, la Lambda la ignora.
    
- **Caso de uso real:** Ahorro brutal de costos en entornos _Non-Prod_ (Dev, QA, Testing). Jamás se usa para Producción.