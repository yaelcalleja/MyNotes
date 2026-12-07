- **¿Para qué sirven?**
    
    - Permiten que tus instancias EC2 en redes privadas (sin internet) accedan a los servicios públicos de AWS (S3, DynamoDB, CloudWatch, etc.).
        
    - Todo el tráfico viaja por la red interna de AWS, nunca toca el internet público.
        
    - Te ahorras el costo masivo de procesar todo ese tráfico a través de un NAT Gateway.
        
- **Tipo 1: Gateway Endpoint (El Gratis y Limitado)**
    
    - **Soporta SOLO DOS SERVICIOS:** **Amazon S3** y **DynamoDB**. (Si ves estos dos en el examen, esta es la respuesta).
        
    - **Costo:** 100% **Gratis**.
        
    - **¿Cómo funciona?** No usa IPs. Tienes que ir a la **Route Table** de tu subnet privada y agregar una ruta apuntando al Gateway Endpoint (`vpce-...`).
        
- **Tipo 2: Interface Endpoint (El versátil que cobra)**
    
    - **Soporta:** Prácticamente todos los demás servicios de AWS (CloudWatch, SNS, SQS, KMS, etc.).
        
    - **Ojo:** S3 y DynamoDB **también** tienen Interface Endpoint. Si el acceso viene de **on-premises (VPN/Direct Connect)** o de otra región por peering/TGW, el Gateway Endpoint no sirve → usa Interface Endpoint.
        
    - **Costo:** **Sí cobra** (tarifa por hora + GB procesados).
        
    - **¿Cómo funciona?** Te inyecta una interfaz de red (**ENI**) con una IP privada directamente dentro de tu Subnet. No usas Route Tables; usa resolución DNS automática.
        
    - **Seguridad obligatoria:** Como es una ENI, requiere que le ataches un **Security Group** permitiendo el tráfico entrante por el puerto **443 (HTTPS)** desde tus instancias.
        
- **Control de acceso (Trampa de examen 🚨):**
    
    - **Endpoint Policy:** Policy que le pegas al endpoint para limitar qué se puede hacer a través de él (la default deja todo). No reemplaza a las policies de IAM ni a la Bucket Policy.
        
    - **"Que el bucket solo acepte tráfico desde mi endpoint"** → Bucket Policy con la condición **`aws:SourceVpce`** (Deny si no viene de ese endpoint). Ojo: también te bloquea la consola.
        
    - **Exponer TU propio servicio a otras VPCs/cuentas sin peering** → **Endpoint Service (PrivateLink)**: pones tu app detrás de un **Network Load Balancer** y el cliente crea un Interface Endpoint.

---
🔗 **Fuentes**
- [Gateway endpoints - AWS PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html)
- [Access an AWS service using an interface VPC endpoint - AWS PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html)
- [AWS PrivateLink for Amazon S3 (Gateway vs Interface) - Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html)
- [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html)
- [Controlling access from VPC endpoints with bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html)
- [Share your services through AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-share-your-services.html)
