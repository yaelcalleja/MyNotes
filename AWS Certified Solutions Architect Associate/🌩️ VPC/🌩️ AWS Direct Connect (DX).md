- **¿Qué es Direct Connect (DX)?**
    
    - Es una conexión de red física y dedicada entre tu Data Center (On-Premises) y la red de AWS.
        
    - El tráfico **NUNCA** toca el internet público.
        
    - Diseñado para transferencias masivas de datos, baja latencia y consistencia de red.
        
- **Tipos de Conexión (El factor tiempo y capacidad):**
    
    - **Dedicated Connection:** Solicitas un puerto físico entero solo para ti (1 Gbps, 10 Gbps, 100 Gbps). Tarda un mes o más en instalarse.
        
    - **Hosted Connection:** Solicitada a través de un Partner de AWS. El cable ya existe, te dan una "rebanada" (50 Mbps hasta 10 Gbps). Se aprovisiona rápido (horas/días). Ojo: Las unidades siempre son **Gigabits por segundo (Gbps)**.
        
- **Interfaces Virtuales (VIFs - ¿A dónde me conecto?):**
    
    - **Private VIF:** Para acceder a recursos en redes privadas dentro de tu VPC (ej. Instancias EC2).
        
    - **Public VIF:** Para acceder a los servicios públicos de AWS (ej. Amazon S3, DynamoDB) a través del cable privado, sin salir a internet.
        
- **Seguridad y Cifrado (Trampa de Examen 🚨):**
    
    - Direct Connect **NO** está cifrado por defecto. Es privado, pero va en texto plano.
        
    - Para cifrado de grado militar (IPsec) y cumplimiento normativo, debes configurar una **Site-to-Site VPN sobre la conexión Direct Connect**.