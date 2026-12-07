- **¿Qué es?** Es el servicio de **Infrastructure as Code (IaC)** nativo de AWS. Sirve para desplegar y gestionar tu infraestructura usando código.
    
- **Enfoque Declarativo:** Tú le dices el **QUÉ** quieres (ej. "quiero 3 EC2 y un RDS") y AWS se encarga del **CÓMO** aprovisionarlo. No tienes que programar el paso a paso.
    
- **Beneficios principales:**
    
    - **Control de versiones:** Tu infraestructura vive en código. Si algo truena, checas los _commits_ y ves quién rompió qué.
        
    - **Cost Estimation:** Te permite calcular de a cómo va a ser el golpe (el billete) _antes_ de desplegar la infra.
        
    - **Automatización y Repetitividad:** Despliegas lo mismo en `dev`, `qa` y `prod` sin errores de "dedo".
        
- **CloudFormation Designer:** (Ya reemplazado por **Infrastructure Composer**, que hoy es la herramienta recomendada). Una herramienta visual en la consola de AWS. Te permite dibujar tu arquitectura y que te escupa el código, o meterle el código y que te dibuje el diagrama. Excelente para ver qué estás haciendo.
    
- **🔥 Clave de Examen - Drift Detection:** Es la función que usas para saber si algún _cowboy_ se metió a la consola a cambiar configuraciones a mano, haciendo que la realidad ya no coincida con tu plantilla de CloudFormation.
    
- **🔥 Clave de Examen - StackSets:** Para desplegar el mismo stack en **muchas cuentas y regiones con una sola operación** (ej. la misma config de seguridad en toda la Organization) → **StackSets**.

---
🔗 **Fuentes**
- [What is AWS Infrastructure Composer?](https://docs.aws.amazon.com/infrastructure-composer/latest/dg/what-is-composer.html)
- [Managing stacks across accounts and Regions with StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)
