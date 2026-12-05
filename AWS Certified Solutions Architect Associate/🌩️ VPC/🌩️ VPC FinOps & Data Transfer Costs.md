- **La Regla de Oro de AWS (Ingreso vs Salida):**
    
    - **Data Transfer IN (Ingreso):** Meter datos hacia AWS desde internet es **SIEMPRE GRATIS**.
        
    - **Data Transfer OUT (Salida):** Sacar datos de AWS hacia internet **SIEMPRE CUESTA** (aprox. $0.09/GB).
        
- **Tráfico Interno (EC2 a EC2):**
    
    - **Misma AZ + IP Privada:** 100% Gratis. (La arquitectura más barata).
        
    - **Distinta AZ + IP Privada (Inter-AZ):** Cuesta **$0.02/GB** en total ($0.01 por salir de AZ-A y $0.01 por entrar a AZ-B). Requerido para Alta Disponibilidad (HA).
        
    - **Misma o Distinta AZ + IP Pública:** ¡Trampa de examen! No te cobran como internet ($0.09/GB), pero sí **$0.01/GB en cada dirección** aunque estén en la **misma AZ** (lo que con IP privada era gratis). **Siempre usa IPs privadas para comunicación interna.**
        
- **El Hack de Amazon S3 + CloudFront:**
    
    - Descargar de S3 directo al público: ~$0.09/GB.
        
    - Transferir de S3 hacia CloudFront: **GRATIS ($0.00/GB).**
        
    - Descargar de CloudFront al público: ~$0.085/GB.
        
    - **El verdadero ahorro:** El caché de los _Edge Locations_ de CloudFront absorbe el tráfico. Reduces drásticamente las peticiones GET a S3 y evitas sobrecargas.
        
- **VPC Endpoints vs NAT Gateway:**
    
    - **NAT Gateway:** Te cobra una tarifa plana por hora + $0.045 por cada GB procesado.
        
    - **VPC Endpoints (Gateway):** Para S3 y DynamoDB son **100% GRATIS**. Nunca uses un NAT Gateway para que tus instancias privadas hablen con S3.
        
    - **VPC Endpoints (Interface):** Cobran una tarifa por hora menor y aprox. $0.01/GB procesado. Sigue siendo más barato que el NAT Gateway.

---
🔗 **Fuentes**
- [Amazon EC2 On-Demand Pricing (Data Transfer) - AWS](https://aws.amazon.com/ec2/pricing/on-demand/)
- [Understanding data transfer charges - AWS Data Exports User Guide](https://docs.aws.amazon.com/cur/latest/userguide/cur-data-transfers-charges.html)
- [Amazon S3 Pricing (Data Transfer) - AWS](https://aws.amazon.com/s3/pricing/)
- [Amazon VPC Pricing (NAT Gateway) - AWS](https://aws.amazon.com/vpc/pricing/)
- [AWS PrivateLink Pricing - AWS](https://aws.amazon.com/privatelink/pricing/)
- [Gateway endpoints - AWS PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html)
