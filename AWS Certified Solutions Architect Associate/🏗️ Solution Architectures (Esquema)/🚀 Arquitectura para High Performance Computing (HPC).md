### 🚚 Moviendo la data a AWS (Data Transfer)

- **AWS Snowball**: Dispositivos físicos (maletitas de hardware) para mover Terabytes o Petabytes de data offline cuando el internet no da abasto.
    
- **AWS Direct Connect**: Conexión de red dedicada y privada (fibra óptica) directa desde tu data center on-premise hasta AWS. Cero internet público.
    
- **AWS DataSync**: El agente automatizado para sincronizar o migrar data masiva desde on-premise hacia AWS (S3, EFS, FSx) de forma rapidísima.
    

### 🧠 Compute & Networking para HPC

- **Cluster Placement Group**: Agrupa tus instancias EC2 en un **mismo rack dentro de la misma AZ**.
    
    - _Pro_: Red ultra rápida y latencia súper baja entre nodos.
        
    - _Contra_: Riesgo de error **Insufficient Capacity** si intentas agregar muchas instancias después y el rack físico ya está lleno.
        
- **EC2 Enhanced Networking (SR-IOV)**: Le da a la VM acceso más directo al hardware de red físico, brincándose la hipervisora para mejorar el throughput.
    
    - **Elastic Network Adapter (ENA)**: Es el estándar moderno. Soporta hasta **100 Gbps**.
        
    - **Intel 82599 Virtual Function (VF)**: El abuelo (_Legacy_). Soporta hasta **10 Gbps** (Ojo, sigue saliendo en el examen).
        
- **Elastic Fabric Adapter (EFA)**: El ENA con esteroides, diseñado 100% para HPC y Machine Learning.
    
    - **Keyword de examen: OS Bypass** (Omitir el Sistema Operativo).
        
    - Se salta el kernel de Linux para que tu aplicación (usando MPI) hable directo con el hardware de red.
        
    - Es lo que te da la latencia mínima absoluta necesaria para clústeres que hacen cálculos pesados juntos.