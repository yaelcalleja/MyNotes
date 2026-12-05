- **¿Qué diablos es un Bastion Host (Jump Server)?**
    
    - Es una instancia EC2 en una **Public Subnet**.
        
    - **Único propósito:** Servir como puente seguro para administrar tus instancias privadas (entrar por SSH/RDP).
        
    - **NO enruta tráfico de internet:** No lo uses como proxy para que tu base de datos descargue cosas (para eso se usa el **NAT Gateway**).
        
- **Arquitectura Segura (Security Group Chaining):**
    
    - **Security Group del Bastion:** Permite tráfico SSH (Puerto 22) **solo** desde tu IP pública de tu casa/oficina.
        
    - **Security Group de la Instancia Privada:** Permite tráfico SSH, pero en el Origen (_Source_) **NO pones IPs**. Pones el **ID del Security Group del Bastion**.
        
    - **¿Por qué?** Porque si el Bastion cambia de IP, no tienes que actualizar reglas a mano. Es dinámico y es la mejor práctica del examen.

---
🔗 **Fuentes**
- [Security group rules (Security group referencing)](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)
