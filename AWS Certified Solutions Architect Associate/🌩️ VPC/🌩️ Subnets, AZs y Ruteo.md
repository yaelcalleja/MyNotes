- **Anatomía de una Subnet:**
    
    - Es un segmento de tu VPC.
        
    - **Regla de oro geográfica:** Una subnet vive y muere en **UNA SOLA Availability Zone (AZ)**. Jamás cruza a otra AZ.
        
    - **High Availability (HA):** Para sobrevivir a desastres, siempre debes crear subnets en **múltiples AZs** dentro de la misma región.
        
- **El "Impuesto" de AWS (Las 5 IPs reservadas):**
    
    - En cualquier subnet, AWS te confisca las primeras 4 y la última IP del CIDR.
        
    - **¿Para qué?** Red, VPC Router, Servidor DNS, uso futuro y Broadcast.
        
    - Ej: Si tu CIDR te da 16 IPs, solo puedes usar 11 para tus instancias EC2.
        
- **¿Qué hace a una Subnet Pública o Privada?**
    
    - No existe un botón de "Pública/Privada" al crearla.
        
    - Todo se define por la **Route Table** (Tabla de Rutas) asociada a esa subnet.
        
    - **Subnet Pública:** Su Route Table tiene una ruta que manda el tráfico de internet (`0.0.0.0/0`) hacia un **Internet Gateway (IGW)**. Aquí pones tus Web Servers o Load Balancers.
        
    - **Subnet Privada:** Su Route Table **NO** tiene ruta directa al IGW. Nadie de internet le puede iniciar conexión; si necesita salir (parches, APIs), usa un **NAT** (si no tiene ninguna ruta fuera de la VPC, AWS la llama **Isolated subnet**). Aquí escondes tu base de datos (RDS) o servidores backend.

---
🔗 **Fuentes**
- [Subnets for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
- [Subnet CIDR blocks (IPs reservadas)](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html)
