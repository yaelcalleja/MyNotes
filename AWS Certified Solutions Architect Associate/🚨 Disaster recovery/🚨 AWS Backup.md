### El Centro de Mando

- Es un servicio **centralizado** para administrar y automatizar respaldos.
    
- Soporta casi todo lo que guarda datos: **EC2, EBS, EFS, RDS, DynamoDB, Aurora, S3, Storage Gateway**, etc.
    
- Es **Cross-Region** (copia respaldos a otras regiones) y **Cross-Account** (copia a otras cuentas).
    

### Backup Plans (Los Cronjobs con esteroides)

- Define **cuándo** se hacen los respaldos (frecuencia / CRON) y a qué hora (Backup Windows).
    
- Maneja las **Lifecycle Policies**: Puedes decirle que después de 30 días, mueva el backup a un almacenamiento súper barato (como Cold Storage / Glacier) para ahorrar lana.
    

### La Seguridad (Preguntas de Examen)

- **AWS Organizations:** El servicio que necesitas habilitar a fuerza para manejar políticas de AWS Backup en múltiples cuentas de tu empresa al mismo tiempo.
    
- **AWS Backup Vault Lock:** La bóveda de adamantium.
    
    - Usa el modelo **WORM (Write Once, Read Many)**.
        
    - Una vez bloqueado en modo **Compliance** (y pasado el grace time), **NADIE (ni el usuario root, ni un administrador, ni AWS)** puede borrar el respaldo o alterar su tiempo de retención. En modo **Governance**, quien tenga los permisos IAM adecuados sí puede quitar el lock.
        
    - Tu mejor defensa contra ataques de **Ransomware** o errores humanos catastróficos.

---
🔗 **Fuentes**
- [AWS Backup Vault Lock](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html)
