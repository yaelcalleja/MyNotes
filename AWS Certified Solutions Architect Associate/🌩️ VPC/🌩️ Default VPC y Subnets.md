- **¿Qué es la Default VPC?**
    
    - Es una VPC que AWS te deja lista y pre-configurada en **todas las Regiones** desde que creas tu cuenta.
        
    - Sirve para que puedas lanzar una instancia EC2 rápidamente sin tener que romperte la cabeza configurando redes.
        
- **¿Por qué tiene salida a Internet por defecto? (No es magia):**
    
    - Ya trae conectado un **Internet Gateway (IGW)**.
        
    - Ya tiene una **Route Table** configurada que manda el tráfico externo (`0.0.0.0/0`) hacia ese IGW.
        
    - Configura automáticamente tus instancias EC2 con **IPs Públicas**.
        
- **Reglas de ORO sobre la geografía en AWS (¡De examen!):**
    
    - Una **VPC** vive en **UNA SOLA Región** (ej. _us-east-1_). No puede cruzar a otra región.
        
    - Una **Subnet** (subred) es un pedacito de la VPC y vive en **UNA SOLA Availability Zone (AZ)**.
        
    - **JAMÁS** una subnet puede cruzar a otra AZ, y ni de broma a otra Región.
        
- **¿Qué pasa si borras la Default VPC por error?**
    
    - No pasa nada grave, pero para recuperarla no la creas a mano. AWS tiene un botón mágico en la consola llamado _"Create Default VPC"_ que te arma una Default VPC **nueva** con la config de fábrica (la vieja no se puede restaurar).

---
🔗 **Fuentes**
- [Default VPCs](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html)
- [Default VPC components](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc-components.html)
- [Default subnets](https://docs.aws.amazon.com/vpc/latest/userguide/default-subnet.html)
- [Work with your default VPC and default subnets](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-default-vpc.html)
- [Subnets for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
