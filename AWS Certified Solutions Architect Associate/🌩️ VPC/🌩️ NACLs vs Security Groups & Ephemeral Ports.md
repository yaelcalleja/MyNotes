- **Security Groups (El cadenero del antro - Stateful):**
    
    - Actúan a nivel de **Instancia (EC2)**.
        
    - Son **Stateful (Tienen memoria):** Si dejas entrar el tráfico, el SG automáticamente lo deja salir. Si tu EC2 inicia una petición hacia afuera, el SG automáticamente deja entrar la respuesta. No tienes que configurar reglas de regreso.
        
    - Solo soportan reglas de **ALLOW** (permitir). Todo lo demás está denegado por defecto.
        
    - Evalúan **TODAS** las reglas antes de decidir (no tienen número ni orden, a diferencia del NACL).
        
- **NACLs - Network Access Control Lists (El guardia de la frontera - Stateless):**
    
    - Actúan a nivel de **Subnet**.
        
    - Son **Stateless (Amnésicos):** Cada paquete se evalúa al entrar (Inbound) y al salir (Outbound). Si mandas tráfico afuera, necesitas una regla explícita que permita a la respuesta regresar.
        
    - Soportan reglas de **ALLOW** y de **DENY** (perfectos para banear IPs específicas).
        
- **Reglas de oro de los NACLs:**
    
    - **Relación:** Una Subnet solo tiene 1 NACL. Pero un NACL puede proteger a múltiples Subnets a la vez.
        
    - **El Default NACL:** Si creas una VPC, AWS te da un NACL por defecto que **permite TODO** el tráfico Inbound y Outbound (para que no llores haciendo debugging).
        
    - **Custom NACL:** Si creas un NACL nuevo tú mismo, por defecto **bloquea TODO**.
        
    - **Orden de evaluación:** Se evalúan por su número (del 1 al 32766). La primera regla que hace _match_, gana. AWS recomienda espaciarlas de 100 en 100 (100, 200, 300) para tener espacio y meter reglas en medio si te equivocas.
        
    - **El Asterisco (*):** Es la regla final invisible. Si el tráfico no hace _match_ con ninguna de tus reglas numeradas, cae en el `*` y es denegado implícitamente.
        
- **Ephemeral Ports (Puertos Efímeros):**
    
    - Son puertos altos (generalmente **1024 - 65535**) que el sistema operativo abre temporalmente del lado del cliente para recibir la respuesta de un servidor.
        
    - Como el NACL es **Stateless**, siempre debes abrir este rango de puertos altos en la dirección de retorno para que tus aplicaciones puedan comunicarse.

---
🔗 **Fuentes**
- [Compare security groups and network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html)
- [Control subnet traffic with network access control lists](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html)
- [Default network ACL for a VPC](https://docs.aws.amazon.com/vpc/latest/userguide/default-network-acl.html)
- [Custom network ACLs for your VPC (Ephemeral ports)](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html)
- [Control traffic to your AWS resources using security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html)
