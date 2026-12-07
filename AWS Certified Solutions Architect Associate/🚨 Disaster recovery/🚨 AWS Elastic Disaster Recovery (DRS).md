### ¿Qué es y cómo funciona?

- Es el servicio para hacer **Disaster Recovery** rápido y barato hacia AWS.
    
- Funciona instalando un **AWS Replication Agent** en tus servidores físicos o virtuales.
    
- Hace **Continuous Block-level Replication** (copia cada bloque de disco que cambia en tiempo real, no a nivel archivo).
    

### RPO y RTO (Claves de Examen)

- **RPO (Pérdida de datos):** De **segundos**. Como replica en tiempo real, casi no pierdes nada.
    
- **RTO (Downtime):** De **minutos**. Es lo que tarda AWS en agarrar esos discos y bootear las EC2 grandotas.
    

### Arquitectura de Costos (El truco)

- **Día normal:** No pagas servidores gigantes. AWS levanta **Replication Servers** (EC2 súper baratos) solo para recibir la data y guardarla en volúmenes EBS.
    
- **Durante el desastre (Failover):** DRS apaga los servers baratos y levanta tus **Recovery Instances** (ahora sí, las EC2 con todo el poder y RAM).
    

### Casos de Uso

- **On-Premise a AWS:** Tu data center físico se inunda -> levantas todo en AWS.
    
- **AWS a AWS:** Falla la región `us-east-1` -> levantas todo en `us-west-2` (Cross-Region DR).
    
- **Otra nube a AWS:** Azure/GCP se cae -> levantas en AWS.
    
- **Failback:** Cuando tu data center físico revive, DRS te permite regresar los datos parcheados de vuelta a tus fierros (On-Premise).

---
🔗 **Fuentes**
- [What is Elastic Disaster Recovery?](https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html)
- [AWS Elastic Disaster Recovery FAQs](https://aws.amazon.com/disaster-recovery/faqs/)
