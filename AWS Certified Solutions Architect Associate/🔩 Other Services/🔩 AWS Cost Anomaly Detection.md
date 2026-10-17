- **¿Qué es?** Un guardián automático que usa **Machine Learning** para vigilar los patrones de gasto de tu infraestructura.
    
- **¿Cómo funciona?** Estudia tu cuenta para crear una línea base de consumo normal. Si detecta un _spike_ (un pico loco e inusual de costos), te dispara una notificación (por correo o SNS) para que investigues la raíz del problema.
    
- **El caso de uso real:** Te salva la vida detectando errores de dedo (ej. un _dev_ levantó 50 instancias gigantes por error) o hackeos (alguien minando cripto) **antes** de que termine el ciclo de facturación y el daño sea irreversible.
    
- **🔥 Clave de Examen - Anomaly Detection vs AWS Budgets:**
    
    - **Budgets:** Evalúa totales. "Avísame si el gasto global pasa de X dólares".
        
    - **Anomaly Detection:** Evalúa comportamiento. "Tu gasto total es bajo, pero este servicio de repente está gastando 500% más rápido de lo normal. ¡Alerta!".