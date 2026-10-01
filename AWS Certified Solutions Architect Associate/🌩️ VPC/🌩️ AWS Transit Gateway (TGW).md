- **¿Qué es y para qué sirve?**
    
    - Es un enrutador central de red (Transitive Routing) que simplifica topologías complejas.
        
    - Pasa de un modelo caótico _Full Mesh_ (VPC Peering) a un modelo de estrella limpio (**Hub-and-Spoke**).
        
    - En lugar de miles de conexiones Peering, solo necesitas conectar tus VPCs o VPNs al Transit Gateway mediante _Attachments_.
        
- **Características Avanzadas (Nivel Examen):**
    
    - **ECMP (Equal-Cost Multi-Path):** Es la capacidad de agregar el ancho de banda de múltiples túneles Site-to-Site VPN. Si tienes cuatro túneles de 1.25 Gbps, el TGW los suma para darte 5 Gbps efectivos.
        
    - **Cross-Account:** Puedes compartir tu Transit Gateway con otras cuentas de AWS de tu misma Organización usando **AWS RAM (Resource Access Manager)**.
        
    - **Global Peering:** Puedes interconectar un Transit Gateway de una región con otro en otra región.
        
    - **Multicast:** Es el _único_ servicio en AWS que soporta tráfico Multicast (enviar el mismo flujo de datos a múltiples recursos simultáneamente, muy usado en servicios financieros o streaming de video).
        
- **Integración con On-Premises:**
    
    - Puedes conectar tus Site-to-Site VPN o tu Direct Connect directamente al Transit Gateway, dándole a tu oficina física acceso instantáneo a todas las VPCs conectadas sin tener que crear reglas individuales.