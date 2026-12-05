- **¿Qué es Direct Connect (DX)?**
    
    - Es una conexión de red física y dedicada entre tu Data Center (On-Premises) y la red de AWS.
        
    - El tráfico **NUNCA** toca el internet público.
        
    - Diseñado para transferencias masivas de datos, baja latencia y consistencia de red.
        
- **Tipos de Conexión (El factor tiempo y capacidad):**
    
    - **Dedicated Connection:** Solicitas un puerto físico entero solo para ti (1 Gbps, 10 Gbps, 100 Gbps, 400 Gbps). Tarda un mes o más en instalarse.
        
    - **Hosted Connection:** Solicitada a través de un Partner de AWS. El cable ya existe, te dan una "rebanada" (50 Mbps hasta 25 Gbps). Se aprovisiona rápido (horas/días). Ojo con las unidades: las chicas van en **Mbps** (50–500 Mbps) y las grandes en **Gbps** (1–25 Gbps).
        
- **Interfaces Virtuales (VIFs - ¿A dónde me conecto?):**
    
    - **Private VIF:** Para acceder a recursos en redes privadas dentro de tu VPC (ej. Instancias EC2).
        
    - **Public VIF:** Para acceder a los servicios públicos de AWS (ej. Amazon S3, DynamoDB) a través del cable privado, sin salir a internet.
        
    - **Transit VIF:** Para llegar a uno o varios **Transit Gateways** (vía un Direct Connect Gateway).
        
- **Seguridad y Cifrado (Trampa de Examen 🚨):**
    
    - Direct Connect **NO** está cifrado por defecto. Es privado, pero va en texto plano.
        
    - Para cifrado de grado militar (IPsec) y cumplimiento normativo, debes configurar una **Site-to-Site VPN sobre la conexión Direct Connect**.
        
    - Alternativa en capa 2: **MACsec**, solo en Dedicated Connections (no Hosted) y cifra solo el tramo de tu router a la ubicación DX.

---
🔗 **Fuentes**
- [Dedicated Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/dedicated_connection.html)
- [Hosted Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html)
- [Direct Connect virtual interfaces and hosted virtual interfaces](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html)
- [Encryption in AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- [MAC Security in Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)
