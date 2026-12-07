- **¿Qué es?** Es un servicio de **Marketing, Comunicación y User Engagement**. Cero que ver con monitoreo de infraestructura o PagerDuty. (Ojo: Pinpoint terminó su soporte el **30 oct 2026**; segmentos, campañas y journeys pasan a **Amazon Connect**, y SMS/voz/push a **AWS End User Messaging**).
    
- **Canales que soporta:** Envía correos (emails), SMS, notificaciones Push a celulares y mensajes de voz.
    
- **🔥 Clave de Examen - Pinpoint vs SNS:**
    
    - Usa **SNS** para alertas operativas (ej. "¡Se cayó el servidor!") o para que los microservicios hablen entre ellos.
        
    - Usa **Pinpoint** para campañas dirigidas a clientes (ej. "¡Vuelve, dejaste unos tenis en tu carrito!").
        
- **El Superpoder (Segmentación):** Pinpoint analiza el comportamiento de los usuarios en tu app. Te permite crear segmentos de audiencia muy granulares basados en sus acciones, ubicación o dispositivo para mandarles publicidad o retenerlos.
    
- **Campañas:** Te permite programar flujos de mensajes (Journeys) automatizados para los clientes, algo que SNS simplemente no puede hacer de forma nativa.

---
🔗 **Fuentes**
- [Amazon Pinpoint end of support](https://docs.aws.amazon.com/pinpoint/latest/userguide/migrate.html)
