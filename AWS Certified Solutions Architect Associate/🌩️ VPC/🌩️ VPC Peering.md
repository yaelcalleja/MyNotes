- **¿Qué es?**
    
    - Es una conexión de red directa y privada entre dos VPCs.
        
    - El tráfico viaja por el backbone privado de AWS (nunca toca el internet público).
        
    - **No discrimina:** Funciona entre VPCs de la misma región, distintas regiones (Cross-Region) y hasta distintas cuentas de AWS (Cross-Account).
        
- **Reglas de ORO para el examen:**
    
    - **Cero Overlapping CIDRs:** Si ambas VPCs tienen el rango `10.0.0.0/16`, AWS te va a mandar a volar. No puedes hacer peering con redes que tengan IPs superpuestas.
        
    - **NO es Transitivo:** A -> B y B -> C **NO** significa A -> C. Si quieres que A hable con C, tienes que crear un peering directo entre ellos.
        
    - **La conexión no es mágica:** Después de aceptar el Peering (el estado cambia a _Active_), **TIENES** que ir a las **Route Tables** de ambas VPCs y agregar la ruta apuntando al Peering Connection (empieza con `pcx-...`). Si no actualizas las rutas, no hay comunicación.
        
    - **Nada de "edge to edge":** La VPC B **no** puede usar el IGW, NAT, VPN/Direct Connect ni el Gateway Endpoint de S3 de la VPC A a través del peering.
        
    - **Security Groups:** Puedes referenciar el SG de la VPC vecina (incluso de otra cuenta, con `cuenta/sg-xxx`) **solo si están en la misma región**. Cross-Region → usas el CIDR.

---
🔗 **Fuentes**
- [What is VPC peering? - Amazon VPC Peering Guide](https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html)
- [How VPC peering connections work (limitaciones) - Amazon VPC Peering Guide](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html)
- [Update your security groups to reference peer security groups](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-security-groups.html)
