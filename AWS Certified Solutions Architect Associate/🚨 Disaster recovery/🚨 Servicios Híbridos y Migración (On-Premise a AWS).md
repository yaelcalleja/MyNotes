### Amazon Linux en tu propio Data Center

- AWS te deja descargar **Amazon Linux 2 y 2023** en formato de máquina virtual (`.iso`, `.ova`, etc.).
    
- Lo corres en tu propio hardware (VMware, VirtualBox, Hyper-V).
    
- **¿Para qué?** Para que tus desarrolladores programen en local sobre el _mismo_ sistema operativo que usarán en producción en EC2.
    

### AWS VM Import / Export

- Agarras una máquina virtual que ya existe en tu On-Premise (ej. un `.ova`), la subes a **S3**, y AWS la convierte en una **AMI** (Amazon Machine Image).
    
- También funciona de reversa (Export): Sacas una EC2 y te la llevas a tu casa.
    
- **El lado malo:** Es un proceso _Offline_. Requiere apagar la VM local para exportarla de forma segura (**Alto Downtime**).
    

### AWS Application Migration Service (MGN)

- Es la herramienta oficial para hacer **Lift and Shift** (agarrar tu app local y aventarla a AWS sin reescribir código).
    
- Usa el mismo motor que DRS: instala un agente y hace **replicación continua de bloques** hacia instancias EC2 chiquitas.
    
- **La ventaja:** Te permite migrar con **Cero Downtime** en la sincronización. Solo hay un corte mínimo el día que haces el "cutover" (cambio de tráfico).
    

### ⚔️ El Versus del Examen: MGN vs DRS

Suenan igual, funcionan casi igual por debajo, pero el caso de uso es distinto:

- **AWS MGN (Mudanza):** Es un viaje de **IDA**. Te mudas a AWS definitivamente. Es gratis por 90 días por servidor. No está pensado para regresar.
    
- **AWS DRS (Seguro de vida):** Es de **IDA Y VUELTA**. Te vas a AWS en la emergencia (Failover) y **regresas a tu On-Premise (Failback)** cuando reparas tu site físico. Lo pagas de forma continua.

---
🔗 **Fuentes**
- [AWS Application Migration Service FAQs](https://aws.amazon.com/application-migration-service/faqs/)
