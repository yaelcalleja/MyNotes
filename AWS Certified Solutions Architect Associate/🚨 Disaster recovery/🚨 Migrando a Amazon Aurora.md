### De Amazon RDS (MySQL / PostgreSQL) hacia Aurora

Tienes dos caminos para migrar una base de datos que _ya vive_ en AWS:

- **Opción A: Snapshot (La opción barata, pero con Downtime)**
    
    - Le tomas una "foto" (Snapshot) a tu RDS actual.
        
    - Restauras ese Snapshot como un nuevo **Aurora DB Cluster**.
        
    - _Problema:_ Tu app se queda sin base de datos (downtime) mientras haces la foto y levantas el clúster nuevo.
        
- **Opción B: Aurora Read Replica (La opción Pro para Cero Downtime)**
    
    - Creas una **Read Replica** de tu RDS, pero con motor Aurora.
        
    - Dejas que se sincronice hasta que el _Replica Lag_ llegue a 0.
        
    - **Promueves (Promote)** la réplica para que sea independiente y acepte escrituras.
        
    - Actualizas el _Endpoint_ en tu aplicación. ¡Downtime de segundos!
        

### De On-Premise (MySQL) hacia Aurora

- **El Botón Mágico (Restore from S3):** Solo funciona si haces el backup físico en tu server local usando **Percona XtraBackup**. Subes los archivos a S3 y Aurora los traga nativamente.
    
- **La Vía Larga (`mysqldump`):** Si usas la herramienta clásica de MySQL, generas un archivo `.sql` gigante. No puedes usar el botón de S3; tienes que correr el script a mano contra el clúster (tarda muchísimo en bases grandes).
    
- **AWS DMS:** Siempre es la vieja confiable si quieres replicación continua (CDC) y cero downtime.
    

### De On-Premise (PostgreSQL) hacia Aurora

- Ojo: **NO existe** el restore de un backup físico desde S3 como en MySQL (Percona), pero sí puedes subir los datos a S3 e importarlos con la extensión **`aws_s3`** de Aurora PostgreSQL.
    
- **Opción 1:** Usar herramientas nativas como **`pg_dump`** (para extraer) y **`pg_restore`** (para importar).
    
- **Opción 2:** Usar **AWS DMS** (lo mejor para bases de datos gordas y productivas).

---
🔗 **Fuentes**
- [Physical migration from MySQL by using Percona XtraBackup and Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.ExtMySQL.S3.html)
- [Importing data from Amazon S3 into an Aurora PostgreSQL DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PostgreSQL.S3Import.html)
