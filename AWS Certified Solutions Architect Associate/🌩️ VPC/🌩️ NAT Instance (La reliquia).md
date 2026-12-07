- **¿Qué es y para qué servía?**
    
    - Es una simple máquina virtual (EC2) configurada para hacer NAT. Antes AWS daba una AMI especial (NAT AMI), pero está basada en Amazon Linux AMI 2018.03 (sin soporte desde dic 2023); hoy si la quieres te armas tu propia NAT AMI (AL2023 + iptables).
        
    - Vive obligatoriamente en la **Public Subnet** y necesita una **Elastic IP** (o una IP pública).
        
    - **Propósito:** Darle salida a internet a los servidores que están en las subnets privadas (para descargar parches, actualizaciones, etc.).
         
- **La regla de oro del Examen (¡TRAP ALERT! 🚨):**
    
    - Si en el examen te mencionan una NAT Instance que "no funciona", la respuesta casi siempre es: **¡Debes deshabilitar el Source/Destination Check!** Si no lo apagas a nivel de la instancia (en la consola de EC2), bloqueará todo el tráfico que intente pasar por ella.
        
- **¿Por qué ya no se recomienda? (Desventajas operativas):**
    
    - **No escala automáticamente:** Si te quedas sin ancho de banda, tienes que apagarla y hacer **Scale Up** (crecimiento vertical) a mano.
        
    - **No tiene Alta Disponibilidad (HA) nativa:** Si se muere la AZ, se muere tu internet. Para hacerla tolerante a fallos, tienes que armar un desmadre con scripts para actualizar la **Route Table** manualmente.
        
    - Tú administras el sistema operativo (OS patches, seguridad, etc).
        
    - **Lo que sí tiene y el NAT Gateway no:** Le puedes poner **Security Groups**, puede servir de **bastion** y soporta **port forwarding**. Al NAT Gateway no se le asocia Security Group (su tráfico se controla con el NACL de su subnet).

---
🔗 **Fuentes**
- [NAT instances](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_NAT_Instance.html)
- [Enable private resources to communicate outside the VPC (NAT instance setup)](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-nat-instances.html)
- [Compare NAT gateways and NAT instances](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-comparison.html)
