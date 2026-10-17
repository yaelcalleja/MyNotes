- **SSM Run Command:**
    
    - Te permite ejecutar comandos (scripts) en una flota entera de instancias EC2 al mismo tiempo **sin usar SSH** ni Bastion Hosts.
        
    - El _output_ del comando lo puedes ver en la consola, mandarlo a **CloudWatch Logs** o guardarlo en **S3** para auditoría.
        
    - **🔥 Clave de Examen (Control de impacto):** Usas los parámetros **Concurrency** (cuántas a la vez) y **Error Threshold** (cuándo abortar si hay fallos) para no tirar tu producción.
        
- **SSM Patch Manager:**
    
    - Automatiza la instalación de parches de seguridad y actualizaciones de Sistema Operativo en toda tu flota (EC2 y máquinas on-premise si tienen el SSM Agent).
        
- **Maintenance Windows (Ventanas de Mantenimiento):**
    
    - Es un _cron_ con esteroides. Te permite programar horarios específicos (ej. domingo a las 3 AM) para que Patch Manager o Run Command hagan su magia sin interrumpir el horario de negocio.
        
- **SSM Automation:**
    
    - Sirve para automatizar flujos de trabajo de infraestructura usando **SSM Documents** (que SÍ se escriben en JSON o YAML, como los playbooks).
        
    - **🔥 Clave de Examen (Auto-remediación):** Es el motor ideal para arreglar cosas en automático. Arquitectura típica: **AWS Config** detecta una falla de compliance (ej. puerto abierto) ➔ Dispara un evento en **EventBridge** ➔ EventBridge ejecuta un **SSM Automation** document ➔ SSM cierra el puerto automáticamente.