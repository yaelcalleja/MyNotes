- **¿Qué es el RNAT?**
    
    - Es la evolución del NAT clásico. Es un servicio **Altamente Disponible (HA)** que se asocia directamente a nivel de la VPC entera.
        
    - Cuenta con sus propias tablas de ruteo (route tables) integradas para manejar el tráfico hacia internet.
        
- **El fin de los dolores de cabeza (Ventajas clave):**
    
    - **Cero despliegues por AZ:** Elimina la necesidad operativa de desplegar un NAT Gateway independiente en cada Availability Zone. Es un solo recurso compartido para todas las AZs. (Ojo FinOps: NO sale más barato, te cobran por hora **por cada AZ** donde está activo + el GB procesado).
        
    - **Adiós a las subnets de sobra:** Ya no estás obligado a crear _Public Subnets_ en tu VPC con el único propósito de hostear el NAT.
        
    - **Auto-expansión (Cero fricción):** Si mañana decides expandir tu app a una nueva AZ, el RNAT detecta automáticamente los recursos nuevos y expande su cobertura hacia esa zona sin configuración adicional (en modo automático; puede tardar hasta 60 min, mientras tanto sale por otra AZ).
        
    - **Limitación:** No soporta **Private NAT**; para eso sigues usando el NAT Gateway zonal.
        
- **Flujo de tráfico:**
    
    - Las Private Subnets envían su tráfico externo al RNAT.
        
    - El RNAT se conecta directamente con el **Internet Gateway (IGW)** para salir a la web.

---
🔗 **Fuentes**
- [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html)
- [AWS NAT Gateway now supports regional availability](https://aws.amazon.com/about-aws/whats-new/2025/11/aws-nat-gateway-regional-availability)
- [Amazon VPC Pricing](https://aws.amazon.com/vpc/pricing/)
