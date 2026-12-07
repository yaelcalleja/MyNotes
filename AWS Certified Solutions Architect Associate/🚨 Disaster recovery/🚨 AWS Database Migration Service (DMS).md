### ¿Qué hace?

- Migra bases de datos hacia AWS de forma segura y rápida.
    
- **Origen soportado:** On-Premise, instancias EC2, o bases de datos en otras nubes (Azure, GCP).
    
- **El fierro por debajo:** Es literalmente una instancia EC2 administrada por AWS que hace el trabajo pesado de copiar y pegar la data.
    

### Tipos de Migración

- **Homogénea:** Mismo motor (ej. Oracle -> Oracle RDS). Es casi un copiar y pegar directo.
    
- **Heterogénea:** Distintos motores (ej. Microsoft SQL Server -> Amazon Aurora MySQL). Aquí necesitas ayuda extra.
    

### La Dupla Dinámica (Súper clave para el examen)

- **AWS SCT (Schema Conversion Tool):** Es el traductor. Convierte el esquema, las tablas y las vistas del motor origen al motor destino. **SCT NO mueve datos**.
    
- **AWS DMS:** Es el cargador. Una vez que SCT preparó el terreno, DMS mueve los registros (la data real).
    

### Trucos y Conceptos Críticos

- **CDC (Change Data Capture):** La magia de DMS. Lee los _logs_ de transacciones en tiempo real. Permite hacer la migración con **Cero Downtime** porque replica los datos nuevos al vuelo.
    
- **Multi-AZ en DMS:** Sirve estrictamente para **High Availability (HA)**, NO para rendimiento ni balanceo. Si tu instancia de migración crashea en medio de un copiado de 3 días, la réplica en la otra AZ entra al quite y salva el progreso.

---
🔗 **Fuentes**
- [Working with an AWS DMS replication instance](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html)
