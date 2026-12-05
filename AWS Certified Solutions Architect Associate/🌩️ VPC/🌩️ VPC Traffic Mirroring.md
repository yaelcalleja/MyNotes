- **¿Qué es?**
    
    - Una función que copia el tráfico de red entrante y saliente de una interfaz (ENI) en tiempo real (clonado de paquetes).
        
    - Opera fuera de banda (out-of-band), lo que significa que **no añade latencia** a tu aplicación original. Ojo: la copia **sí consume ancho de banda** de la instancia (si hay congestión, AWS tira primero el tráfico espejo para priorizar el de producción).
        
    - Diseñado para inspección profunda de paquetes (Deep Packet Inspection), detección de amenazas y troubleshooting de red complejo.
        
- **La Trampa del Examen (Mirroring vs. Flow Logs):**
    
    - **VPC Flow Logs:** Solo ve **metadatos** (IPs, puertos, bytes, ACCEPT/REJECT). No ve el contenido.
        
    - **VPC Traffic Mirroring:** Captura el **payload completo** (el archivo, el texto, los datos reales que viajan en el paquete).
        
- **Arquitectura (Orígenes y Destinos):**
    
    - **Source (Origen):** Siempre es la Elastic Network Interface (ENI) de la instancia que quieres monitorear.
        
    - **Target (Destino):** ¿A dónde mando la copia del tráfico?
        
        1. **Otra ENI:** Para un análisis rápido en una sola máquina de seguridad.
            
        2. **Network Load Balancer (NLB):** Para entornos de producción grandes. El NLB recibe el tráfico clonado y lo balancea entre una flota entera de instancias de seguridad (Altamente Disponible y Escalable).
            
        3. **Gateway Load Balancer (GWLB) Endpoint:** Usado cuando tienes appliances de seguridad de terceros (ej. firewalls de Palo Alto o Cisco).

---
🔗 **Fuentes**
- [What is Traffic Mirroring? - Amazon VPC Traffic Mirroring Guide](https://docs.aws.amazon.com/vpc/latest/mirroring/what-is-traffic-mirroring.html)
- [Understand traffic mirror target concepts - Amazon VPC Traffic Mirroring Guide](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-considerations.html)
- [Traffic Mirroring limitations - Amazon VPC Traffic Mirroring Guide](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-network-limitations.html)
- [Logging IP traffic using VPC Flow Logs - Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
