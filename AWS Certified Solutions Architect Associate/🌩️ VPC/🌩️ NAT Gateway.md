- **¿Qué es el NAT Gateway?**
    
    - Es un servicio completamente administrado por AWS (Fully Managed) que reemplaza a las viejas NAT Instances.
        
    - **Uso exclusivo:** Darle salida a internet a los servidores en **Subnets Privadas** sin exponerlos.
        
    - Funciona de maravilla (out of the box) y **NO requiere deshabilitar el Source/Destination Check** (eso era solo para las instancias).
        
- **Características Técnicas (¡De examen!):**
    
    - Requiere obligatoriamente que le asignes una **Elastic IP (EIP)** fija.
        
    - Obligatorio que viva dentro de una **Public Subnet** (y esa subnet debe tener ruta hacia un IGW).
        
    - Escala el ancho de banda automáticamente desde **5 Gbps hasta 100 Gbps**.
        
    - Puedes tener otras instancias EC2 viviendo en la misma subnet pública sin problema.
        
- **Alta Disponibilidad (HA) y FinOps:**
    
    - El NAT Gateway es resiliente... **pero solo dentro de su propia Availability Zone (AZ)**.
        
    - **Fallo de diseño:** Si usas 1 solo NAT Gateway para 3 AZs y esa AZ se cae, las otras 2 se quedan sin internet.
        
    - **Best Practice de AWS:** Crear **1 NAT Gateway por cada AZ** que uses.
        
    - **Dolor FinOps:** Te cobran por hora de uso por cada NAT Gateway + una tarifa por cada Gigabyte de datos procesados.
        
- **La Ruta del Tráfico (Route Tables):**
    
    - **Subnet Privada:** Ruta `0.0.0.0/0` -> apunta al **NAT Gateway ID** (`nat-xxx`).
        
    - **Subnet Pública (donde vive el NAT):** Ruta `0.0.0.0/0` -> apunta al **Internet Gateway ID** (`igw-xxx`).