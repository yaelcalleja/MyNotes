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
        
- **La famosa "Default VPC":**
    
    - AWS te regala una en cada región apenas abres la cuenta.
        
    - Siempre usa el CIDR **`172.31.0.0/16`**.
        
    - **Pro-Tip de Examen (VPC Peering):** Como todas las Default VPCs usan el mismo bloque `172.31.x.x`, **NO puedes conectarlas por VPC Peering**.
        
    - Regla de oro: Cero **Overlapping CIDRs** (IPs superpuestas) si quieres rutear tráfico entre VPCs.