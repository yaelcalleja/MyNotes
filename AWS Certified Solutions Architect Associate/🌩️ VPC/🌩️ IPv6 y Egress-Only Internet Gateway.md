- **Comportamiento de IPv6 en AWS:**
    
    - Por defecto, las direcciones IPv6 asignadas a instancias en AWS son **Públicamente Ruteables** (son globalmente únicas). Ojo: desde 2024 existen IPv6 **privadas** (ULA / GUA privada) vía **VPC IPAM**, pero el examen suele asumir "IPv6 = pública".
        
    - **Flexibilidad:** Puedes operar tus subredes en modo _Dual-Stack_ (IPv4 + IPv6) o, en arquitecturas modernas, crear subredes _IPv6-only_.
        
    - **Troubleshooting de Examen:** Si no puedes lanzar una instancia EC2 en una subnet porque "no hay IPs disponibles", el problema **siempre es IPv4**. El espacio de IPv6 es tan vasto que es imposible agotarlo.
        
- **Egress-Only Internet Gateway (EIGW):**
    
    - **Propósito:** Es el equivalente al NAT Gateway, pero exclusivo para **IPv6**.
        
    - **Seguridad (Válvula de un sentido):** Permite tráfico de salida (Egress) desde tus instancias hacia internet, pero **bloquea** todo el tráfico de entrada (Ingress) iniciado desde el exterior.
        
    - Se asocia a nivel de la VPC, al igual que un Internet Gateway clásico.
        
- **Tablas de Rutas (Route Tables):**
    
    - La ruta para "todo internet" en IPv4 es: `0.0.0.0/0`
        
    - La ruta para "todo internet" en IPv6 es: **`::/0`** (apuntando al EIGW si estás en una subnet privada).

---
🔗 **Fuentes**
- [Enable outbound IPv6 traffic using an egress-only internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html)
- [AWS announces private IPv6 addressing for VPCs and subnets](https://aws.amazon.com/about-aws/whats-new/2024/08/aws-private-ipv6-addressing-vpcs-subnets/)
- [Subnets for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)
