- **¿Para qué sirve?** Para permitir que un usuario despliegue infraestructura vía CloudFormation sin darle permisos directos sobre los recursos subyacentes.
    
- **El flujo de delegación (Clave de Examen):**
    
    - El usuario de IAM **no tiene permisos** nativos para crear los recursos (ej. RDS, S3).
        
    - Creas un **IAM Service Role** y a este rol sí le otorgas los permisos necesarios (ej. `rds:CreateDBInstance`).
        
    - Le das al usuario el permiso **`iam:PassRole`**.
        
    - El usuario ejecuta el template y le "pasa" o delega este rol a CloudFormation.
        
    - **CloudFormation asume el rol** y aprovisiona los recursos.
        
- **Beneficio Operativo:** El desarrollador puede levantar su infraestructura automatizada a través del código, pero si intenta ir de _cowboy_ a la consola web de AWS para borrar una base de datos a mano, AWS le dará un portazo en la cara (Access Denied) porque su usuario real no tiene permisos sobre RDS.