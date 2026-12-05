- **¿Qué es el IGW?**
    
    - Es la puerta lógica que permite la comunicación entre tu VPC y el internet público.
        
    - Funciona haciendo NAT (traducción de direcciones) de tu IP Privada a tu IP Pública.
        
- **Reglas de ORO del examen:**
    
    - **Relación 1:1:** Solo puedes atachar **UN (1)** Internet Gateway por cada VPC. Ni más (eso sí, una VPC puede no tener ninguno, como las privadas).
        
    - **Escalamiento automático:** Es un servicio administrado (Fully Managed). Es **Altamente Disponible (HA)** por naturaleza. No se clona, no se escala manualmente, no se le sube la RAM. AWS se encarga de que soporte cualquier tsunami de tráfico.
        
- **La "Trinidad" para tener Internet en una EC2:** Para que una instancia salga a internet, necesitas que se cumplan estas 3 cosas sí o sí:
    
    1. Que la VPC tenga un **Internet Gateway (IGW)** atachado.
        
    2. Que la **Route Table** de su Subnet tenga la ruta `0.0.0.0/0` apuntando a ese IGW.
        
    3. Que la instancia EC2 tenga una **IP Pública** (o Elastic IP) asignada.

---
🔗 **Fuentes**
- [Enable internet access for a VPC using an internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html)
- [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html)
