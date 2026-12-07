### El Problema del Ancho de Banda (El cuello de botella)

Migrar 200 TB no es enchilar gordinhas. Tienes 3 rutas:

- **Internet normal (VPN):** Te puede tomar meses (o medio año) dependiendo de tu velocidad.
    
- **AWS Direct Connect (DX):** Más rápido y privado, pero tarda **alrededor de 1 mes** en que el proveedor instale la fibra óptica física, más un par de semanas en pasar la data.
    
- **Familia AWS Snow (Snowball):** La ruta "Offline". Pides el dispositivo físico, copias los 200 TB en local, y lo regresas por paquetería. Toma **apenas una semana** de inicio a fin. (Ojo: desde el 7 nov 2025 Snowball ya no acepta clientes nuevos; AWS recomienda DataSync o Data Transfer Terminal).
    

### Herramientas de Replicación Online (Los que usan la red)

- _Nota mental:_ Site-to-Site VPN y Direct Connect son solo **los tubos** (la red). Necesitas un software que empuje la data por esos tubos:
    
- **AWS DataSync:** El rey de los **archivos**. Mueve data desde servidores NFS/SMB (On-Premise) hacia S3, EFS o FSx. Optimizado para alto rendimiento sobre la red.
    
- **AWS DMS (Database Migration Service):** El rey de las **Bases de Datos**. Mueve tablas, registros y transacciones, manteniendo las cosas sincronizadas.
    

### El Combo Ganador (Pregunta de Examen 🚨)

¿Cómo migro una base de datos gigantesca de cientos de TB sin downtime y sin saturar mi internet? **Snowball + DMS**

1. Pides un **AWS Snowball Edge**.
    
2. Haces el **Full Load** (la copia pesada inicial) de la base de datos hacia el dispositivo y lo envías a AWS.
    
3. Prendes **AWS DMS** y activas el **CDC (Change Data Capture)**.
    
4. DMS viaja ligero por tu VPN/DX copiando _solo_ los registros nuevos que se escribieron mientras el Snowball estaba en el camión de FedEx.

---
🔗 **Fuentes**
- [AWS Snowball Edge availability change](https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html)
