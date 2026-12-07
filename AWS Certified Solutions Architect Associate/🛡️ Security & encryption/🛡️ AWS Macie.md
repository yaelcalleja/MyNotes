- **¿Qué es?** Es tu auditor de privacidad. Usa Machine Learning y coincidencia de patrones para descubrir y proteger datos sensibles.
    
- **Exclusividad (Regla de Oro):** Macie **SOLO funciona en Amazon S3**. No lee bases de datos, no lee discos, no lee contenedores. Su único ecosistema son los buckets.
    
- **Lo que busca (Palabras clave de examen):**
    
    - **PII:** _Personally Identifiable Information_ (Tarjetas de crédito, pasaportes, nombres, direcciones).
        
    - **PHI:** _Personal Health Information_ (Historiales médicos).
        
    - Credenciales o llaves de acceso que alguien dejó tiradas en un archivo de texto por error.
        
- **Optimización de Costos:**
    
    - Macie cobra por **GB analizado**.
        
    - Para no irte a la quiebra, configura **Discovery Jobs** enfocados usando filtros por **Prefijo** (carpetas específicas) o por **Object Tags** (etiquetas de S3), en lugar de escanear buckets enteros a lo loco.
        
- **Automatización y Respuesta:**
    
    - Si Macie encuentra un archivo con 500 tarjetas de crédito que además tiene acceso público, genera un hallazgo.
        
    - El flujo es: **Macie ➡️ Amazon EventBridge ➡️ Lambda / SNS**.
        
    - _Ejemplo:_ La Lambda recibe la alerta y le quita los permisos públicos a ese archivo de S3 en milisegundos para evitar una fuga de datos.

---
🔗 **Fuentes**
- [What is Amazon Macie?](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)
