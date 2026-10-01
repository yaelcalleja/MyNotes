- **¿Qué es y para qué servía?**
    
    - Es una simple máquina virtual (EC2) pre-configurada por AWS (con una AMI especial) para hacer NAT.
        
    - Vive obligatoriamente en la **Public Subnet** y necesita una **Elastic IP**.
        
    - **Propósito:** Darle salida a internet a los servidores que están en las subnets privadas (para descargar parches, actualizaciones, etc.).
         
- **La regla de oro del Examen (¡TRAP ALERT! 🚨):**
    
    - Si en el examen te mencionan una NAT Instance que "no funciona", la respuesta casi siempre es: **¡Debes deshabilitar el Source/Destination Check!** Si no lo apagas a nivel de la instancia (en la consola de EC2), bloqueará todo el tráfico que intente pasar por ella.
        
- **¿Por qué ya no se recomienda? (Desventajas operativas):**
    
    - **No escala automáticamente:** Si te quedas sin ancho de banda, tienes que apagarla y hacer **Scale Up** (crecimiento vertical) a mano.
        
    - **No tiene Alta Disponibilidad (HA) nativa:** Si se muere la AZ, se muere tu internet. Para hacerla tolerante a fallos, tienes que armar un desmadre con scripts para actualizar la **Route Table** manualmente.
        
    - Tú administras el sistema operativo (OS patches, seguridad, etc).