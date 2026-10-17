- **¿Qué es?** Es la herramienta definitiva para conectarte a tus instancias EC2 por terminal (shell) de forma 100% segura desde la consola web o la CLI de AWS.
    
- **Seguridad nivel Dios:**
    
    - **Cero puertos abiertos:** Adiós al puerto 22 (SSH) o 3389 (RDP). Menos superficie de ataque.
        
    - **Adiós Bastion Hosts:** Te ahorras la lana y la complejidad de mantener servidores salto de acceso.
        
    - **Cero llaves SSH:** No más pesadillas gestionando _key pairs_ y perdiendo archivos `.pem`. El acceso se controla vía políticas de **IAM**.
        
- **Auditoría y Compliance (El chismoso):** Todo lo que el usuario tipea en la consola queda registrado. Puedes mandar esos _logs_ de la sesión directamente a **CloudWatch Logs** o a un bucket de **S3** para auditoría.
    
- **Requisitos para que la magia funcione:**
    
    - El **SSM Agent** debe estar instalado y corriendo en la instancia (la mayoría de las AMIs de Amazon Linux ya lo traen).
        
    - La instancia debe tener un **IAM Role** adjunto (ej. `AmazonSSMManagedInstanceCore`) para que tenga permiso de hablar con el servicio.
        
- **🔥 Clave de Examen - Conectividad Privada:** Si tu EC2 está en una subred privada SIN salida a internet (sin NAT Gateway), el agente SSM morirá intentando conectarse. Para solucionarlo, debes crear un **VPC Endpoint (AWS PrivateLink)** para SSM dentro de tu VPC.