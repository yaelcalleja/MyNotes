- **¿Qué es Site-to-Site VPN?**
    
    - Es un túnel cifrado (IPsec) que conecta tu red física (On-Premises / Tu oficina) con la red privada de AWS.
        
    - El tráfico viaja seguro a través del internet público.
        
- **Los dos extremos del túnel:**
    
    1. **Virtual Private Gateway (VGW):** Es la antena del lado de AWS. Se atacha a tu VPC.
        
    2. **Customer Gateway (CGW):** Es la representación lógica en AWS de tu router físico de la oficina. Para crearlo, solo necesitas darle a AWS la **IP Pública** estática de tu router local.
        
- **Alta Disponibilidad (HA) por diseño (¡De examen!):**
    
    - Al crear una VPN, AWS levanta **DOS túneles** automáticamente para tener redundancia de su lado.
        
    - **Trampa:** Si quieres redundancia de _tu_ lado, debes poner **DOS routers físicos** (2 CGWs distintos) en tu oficina y crear 2 conexiones VPN distintas.
        
- **Ruteo y BGP:**
    
    - **Route Propagation:** Tienes que ir a tu Route Table en AWS y activar esto. Si no, las rutas hacia tu oficina no se agregan y el tráfico no sabe regresar.
        
    - **Enrutamiento Dinámico:** Usa **BGP** (Border Gateway Protocol). Tu router le "enseña" automáticamente sus rutas a AWS.
        
- **VPN CloudHub (El hub de sucursales):**
    
    - **NO es para conectar VPCs** (para eso está el VPC Peering).
        
    - Sirve para **conectar múltiples sitios On-Premises** (ej. Sucursal GDL, MTY y CDMX) entre sí, usando el Virtual Private Gateway (VGW) de AWS como router central.
        
    - El tráfico va de una sucursal física a otra rebotando en el VGW de AWS (usa un modelo hub-and-spoke).