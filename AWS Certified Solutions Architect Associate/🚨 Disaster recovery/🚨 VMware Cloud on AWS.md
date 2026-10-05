### El Fierro por debajo (Pregunta de Examen 🚨)

- AWS no te da instancias virtualizadas normales para esto. Te da instancias **EC2 Bare Metal** (el servidor físico entero) para que VMware instale su propio hipervisor encima.
    

### Casos de Uso y Beneficios

- **Migración sin fricción:** Haces "Lift-and-Shift" sin tener que convertir las máquinas a formato AMI ni refactorizar nada.
    
- **Cero curva de aprendizaje:** Tus Sysadmins locales siguen usando el mismo **vCenter** que ya conocen. No necesitan aprender la consola de AWS.
    
- **vMotion:** Te permite migrar máquinas virtuales en vivo (en caliente) desde tu On-Premise hacia AWS sin downtime.
    

### Integración Nativa

- Tus máquinas virtuales de VMware viven físicamente dentro de los data centers de AWS.
    
- Tienen acceso directo, privado y de alta velocidad a **servicios nativos de AWS** (como S3, RDS, DynamoDB, ALBs) sin tener que salir a pelear al internet público.