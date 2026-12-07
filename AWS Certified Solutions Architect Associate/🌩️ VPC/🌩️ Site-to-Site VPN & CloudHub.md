- **¿Qué es Site-to-Site VPN?**
    
    - Es un túnel cifrado (IPsec) que conecta tu red física (On-Premises / Tu oficina) con la red privada de AWS.
        
    - El tráfico viaja seguro a través del internet público.
        
- **Los dos extremos del túnel:**
    
    1. **Virtual Private Gateway (VGW):** Es la antena del lado de AWS. Se atacha a tu VPC (a una sola). Del lado de AWS también puedes usar un **Transit Gateway** en lugar del VGW.
        
    2. **Customer Gateway (CGW):** Es la representación lógica en AWS de tu router físico de la oficina. Para crearlo, solo necesitas darle a AWS la **IP Pública** estática de tu router local (si tu router está detrás de un NAT, usas la IP pública del NAT y activas **NAT-T**; si usas BGP, también su **ASN**).
        
- **Alta Disponibilidad (HA) por diseño (¡De examen!):**
    
    - Al crear una VPN, AWS levanta **DOS túneles** automáticamente para tener redundancia de su lado.
        
    - **Trampa:** Si quieres redundancia de _tu_ lado, debes poner **DOS routers físicos** (2 CGWs distintos) en tu oficina y crear 2 conexiones VPN distintas.
        
- **Ruteo y BGP:**
    
    - **Route Propagation:** Tienes que ir a tu Route Table en AWS y activar esto. Si no, las rutas hacia tu oficina no se agregan solas (te toca meterlas a mano como rutas estáticas) y el tráfico no sabe regresar.
        
    - **Enrutamiento Dinámico:** Usa **BGP** (Border Gateway Protocol). Tu router le "enseña" automáticamente sus rutas a AWS.
        
- **VPN CloudHub (El hub de sucursales):**
    
    - **NO es para conectar VPCs** (para eso está el VPC Peering).
        
    - Sirve para **conectar múltiples sitios On-Premises** (ej. Sucursal GDL, MTY y CDMX) entre sí, usando el Virtual Private Gateway (VGW) de AWS como router central.
        
    - El tráfico va de una sucursal física a otra rebotando en el VGW de AWS (usa un modelo hub-and-spoke).
        
    - Requiere VPNs con ruteo **dinámico (BGP)** y un **ASN distinto** por cada CGW; las sucursales no deben tener IPs que se traslapen.
        
- **Primos de la VPN (De examen):**
    
    - **Accelerated Site-to-Site VPN:** Usa **Global Accelerator** para meter tu tráfico a la red de AWS en el edge location más cercano. Solo funciona con **Transit Gateway** (el VGW no lo soporta).
        
    - **AWS Client VPN:** VPN administrada para **usuarios individuales** (laptop con cliente OpenVPN) que se conectan desde cualquier lugar. Site-to-Site = la oficina completa; Client VPN = personas.

---
🔗 **Fuentes**
- [What is AWS Site-to-Site VPN?](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)
- [Get started with AWS Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html)
- [Customer gateway options](https://docs.aws.amazon.com/vpn/latest/s2svpn/cgw-options.html)
- [Redundant Site-to-Site VPN connections for failover](https://docs.aws.amazon.com/vpn/latest/s2svpn/vpn-redundant-connection.html)
- [Site-to-Site VPN routing options](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNRoutingTypes.html)
- [Secure communication between Site-to-Site VPN connections using VPN CloudHub](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPN_CloudHub.html)
- [Accelerated AWS Site-to-Site VPN connections](https://docs.aws.amazon.com/vpn/latest/s2svpn/accelerated-vpn.html)
- [What is AWS Client VPN?](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html)
