- **¿Qué es?** El motor de correos de AWS a nivel de infraestructura. Ideal para correos transaccionales o notificaciones de aplicaciones. Soporta el protocolo tradicional **SMTP** y llamadas directas por **API**.
    
- **Bidireccional:** No solo escupe correos, también los **recibe**. Puedes configurar SES para que agarre los correos entrantes y guarde los archivos adjuntos directamente en un bucket de **S3** o dispare una **Lambda**.
    
- **No es un cliente de oficina:** No tiene una interfaz web tipo Outlook para que los usuarios lean correos. Es _backend_ puro.
    
- **🔥 Clave de Examen - Reputación y Bounces:** AWS cuida la reputación de sus IPs con su vida. Si tu app manda correos a direcciones falsas y generas muchos **Bounces** (rebotes) o **Complaints** (quejas de spam), AWS te congela la cuenta.
    
- **Automatización del chisme:** Para proteger tu reputación, tienes que activar algún aviso de bounces/complaints; lo clásico es integrar SES con **Amazon SNS** (también hay email de feedback o event publishing a EventBridge, Firehose o CloudWatch). Así, cada vez que un correo rebota, SES le avisa a SNS, y SNS dispara el chisme al resto de tu arquitectura (Sqs, Lambda, etc.) para que dejes de enviarle correos a ese usuario.

---
🔗 **Fuentes**
- [Setting up event notifications for Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html)
- [Monitoring using Amazon SES event publishing](https://docs.aws.amazon.com/ses/latest/dg/monitor-using-event-publishing.html)
