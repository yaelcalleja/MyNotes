- **¿Qué es?** Es tu perro guardián inteligente (Intrusion Detection System - IDS). Usa Machine Learning e inteligencia de amenazas para detectar comportamientos anómalos en tu cuenta de AWS.
    
- **Regla de oro (Trampa de Examen):** GuardDuty **NO BLOQUEA NADA** por sí solo. Solo detecta y genera alertas (Findings).
    
- **Activación:** _One-click_. No necesitas instalar agentes ni software en tus servidores. Tienes 30 días gratis para probarlo.
    
- **Fuentes de Datos (De dónde saca el chisme):**
    
    - **CloudTrail Logs:** Eventos de la cuenta y la API (ej. logins raros, creación masiva de recursos).
        
    - **VPC Flow Logs:** Tráfico de red (ej. una instancia EC2 comunicándose con un servidor de Comando y Control o minando Bitcoin).
        
    - **DNS Logs:** Consultas de dominios maliciosos.
        
    - **S3 Data Events:** Comportamientos raros en tus buckets.
        
    - **EKS Audit Logs & RDS Login Activity:** Protección para Kubernetes y bases de datos Aurora y RDS (PostgreSQL, MySQL, MariaDB).
        

### ⚡ Automatización y Respuesta (El flujo EDR)

- Como GuardDuty solo ladra, tú tienes que armar la cadena para que muerda.
    
- **El flujo clásico:** GuardDuty detecta algo ➡️ manda un evento a **Amazon EventBridge** ➡️ EventBridge dispara un correo por **SNS** (para avisarte) o ejecuta una función **Lambda** (para auto-remediar).
    
- _Ejemplo de remediación:_ La Lambda toma el evento y modifica una **NACL** para meterle un `DENY` a la IP maliciosa.

---
🔗 **Fuentes**
- [GuardDuty foundational data sources](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html)
- [GuardDuty RDS Protection](https://docs.aws.amazon.com/guardduty/latest/ug/rds-protection.html)
- [Amazon GuardDuty FAQs](https://aws.amazon.com/guardduty/faqs/)
