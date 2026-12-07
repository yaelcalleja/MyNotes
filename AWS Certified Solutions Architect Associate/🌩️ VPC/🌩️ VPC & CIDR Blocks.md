- **El engaño del `/24` en AWS:**
    
    - En on-premises un `/24` te deja 254 IPs libres.
        
    - En AWS un `/24` te da **251 IPs utilizables**.
        
    - **AWS SIEMPRE reserva 5 IPs** en cada subnet:
        
        1. Dirección de **Red**.
            
        2. El **VPC Router** interno.
            
        3. Servidor **DNS** de Amazon.
            
        4. IP reservada para **uso futuro**.
            
        5. Dirección de **Broadcast** (en AWS el broadcast no se usa, pero igual te la roban).
            
- **Límites de tamaño para tu VPC:**
    
    - **Max size (el más grande):** **`/16`** (65,536 IPs). No, no puedes meter una red `/8` en AWS, no te flipes.
        
    - **Min size (el más pequeño):** **`/28`** (16 IPs totales -> **11 utilizables**).
        
    - **¿Te quedaste sin IPs?** El CIDR no se puede agrandar, pero sí puedes asociar **CIDRs secundarios** a la VPC (cada uno también entre `/16` y `/28`, sin overlap).
        
- **La famosa "Default VPC":**
    
    - AWS te regala una en cada región apenas abres la cuenta.
        
    - Siempre usa el CIDR **`172.31.0.0/16`**.
        
    - **Pro-Tip de Examen (VPC Peering):** Como todas las Default VPCs usan el mismo bloque `172.31.x.x`, **NO puedes conectarlas por VPC Peering**.
        
    - Regla de oro: Cero **Overlapping CIDRs** (IPs superpuestas) si quieres rutear tráfico entre VPCs.
        
    - **¿Qué rangos uso?** AWS recomienda los privados del **RFC 1918**: `10.0.0.0/8`, `172.16.0.0/12` y `192.168.0.0/16` (puedes usar un rango público, pero no es lo recomendado).

---
🔗 **Fuentes**
- [Subnet CIDR blocks (IPs reservadas) - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html)
- [VPC CIDR blocks - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html)
- [Default VPC components - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc-components.html)
- [How VPC peering connections work (limitaciones) - Amazon VPC Peering Guide](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html)
