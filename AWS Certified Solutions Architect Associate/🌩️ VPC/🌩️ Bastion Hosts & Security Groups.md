- **¿Qué diablos es un Bastion Host (Jump Server)?**
    
    - Es una instancia EC2 en una **Public Subnet**.
        
    - **Único propósito:** Servir como puente seguro para administrar tus instancias privadas (entrar por SSH/RDP).
        
    - **NO enruta tráfico de internet:** No lo uses como proxy para que tu base de datos descargue cosas (para eso se usa el **NAT Gateway**).
        
- **Arquitectura Segura (Security Group Chaining):**
    
    - **Security Group del Bastion:** Permite tráfico SSH (Puerto 22) **solo** desde tu IP pública de tu casa/oficina.
        
    - **Security Group de la Instancia Privada:** Permite tráfico SSH, pero en el Origen (_Source_) **NO pones IPs**. Pones el **ID del Security Group del Bastion**.
        
    - **¿Por qué?** Porque si el Bastion cambia de IP, no tienes que actualizar reglas a mano. Es dinámico y es la mejor práctica del examen.
        
- **La alternativa moderna (Trampa de examen 🚨):**
    
    - Si piden administrar instancias privadas **sin abrir puertos de entrada, sin bastion y sin manejar llaves SSH** → **AWS Systems Manager Session Manager** (las llamadas quedan en CloudTrail y los logs de la sesión pueden ir a S3 o CloudWatch Logs).
        
    - **EC2 Instance Connect Endpoint:** Te deja hacer SSH/RDP a una instancia privada **sin IP pública**.

---
🔗 **Fuentes**
- [Security group rules (Security group referencing)](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)
- [AWS Systems Manager Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html)
- [Connect using EC2 Instance Connect Endpoint](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-using-eice.html)
