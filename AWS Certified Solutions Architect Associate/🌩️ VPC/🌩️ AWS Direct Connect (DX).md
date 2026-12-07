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
        
- **Resiliencia y Extras (De examen):**
    
    - **Direct Connect Gateway:** Recurso global; con una sola conexión DX llegas a VPCs de **varias regiones** (y de otras cuentas).
        
    - **LAG (Link Aggregation Group):** Junta varias conexiones (LACP) como si fueran una sola. Todas con el **mismo ancho de banda** y en la **misma ubicación DX** (máx. 4, o 2 si son de 100/400 Gbps).
        
    - **Resiliencia:** _High_ = conexiones en 2 ubicaciones DX distintas (SLA 99.9%). _Maximum_ = conexiones separadas en **dispositivos separados en más de una ubicación** (SLA 99.99%), aguanta hasta que se caiga una ubicación completa.
        
    - **Backup barato:** Una **Site-to-Site VPN** como respaldo del DX. Ojo: cada túnel da máx. **1.25 Gbps** y AWS no la recomienda como backup de un DX de más de 1 Gbps (salvo terminándola en un **Transit Gateway** con ECMP).

---
🔗 **Fuentes**
- [Dedicated Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/dedicated_connection.html)
- [Hosted Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html)
- [Direct Connect virtual interfaces and hosted virtual interfaces](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html)
- [Encryption in AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- [MAC Security in Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)
- [Direct Connect gateways](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways-intro.html)
- [Direct Connect link aggregation groups (LAGs)](https://docs.aws.amazon.com/directconnect/latest/UserGuide/lags.html)
- [AWS Direct Connect Resiliency Toolkit](https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency_toolkit.html)
- [AWS Direct Connect Resiliency Recommendations](https://aws.amazon.com/directconnect/resiliency-recommendation/)
