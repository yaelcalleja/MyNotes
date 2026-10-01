### Conceptos Core

- **RPO (Recovery Point Objective):** Pérdida de **DATA**. ¿Cuántos datos aguantas perder? Si tu RPO es de 24 horas, haces un backup diario.
    
- **RTO (Recovery Time Objective):** Pérdida de **TIEMPO** (Downtime). ¿Cuánto te tardas en volver a levantar el changarro después de que se cae todo?
    

### HA vs DR (La trampa del examen)

- **High Availability (HA) = Multi-AZ:** Te salva si se quema un Data Center local. **NO** es Disaster Recovery.
    
- **Disaster Recovery (DR) = Multi-Region:** Te salva si un desastre natural (o un error humano épico) se lleva de corbata a toda una región completa.
    

### Las 4 Estrategias de DR (De más barata/lenta a más cara/rápida)

1. **Backup & Restore**
    
    - El método del abuelo. Haces respaldos y cuando hay bronca, reconstruyes.
        
    - Es la opción **más barata**, pero tiene el **peor RPO y RTO** (te vas a tardar horas o días).
        
2. **Pilot Light (Luz Piloto)**
    
    - Como el calentador de tu casa: mantienes la flama encendida solo en lo vital.
        
    - La **Base de Datos está activa y replicándose** 24/7 (porque la data no espera).
        
    - El **Compute (EC2) está apagado** o en cero. Lo levantas manual o por script solo durante el desastre.
        
3. **Warm Standby**
    
    - Tienes un clon de tu infraestructura en otra región, pero **en versión miniatura**.
        
    - Todo está corriendo (DB, EC2, Balanceadores) pero a **mínima capacidad**.
        
    - Si hay desastre, enrutas el tráfico y le metes galleta haciendo _scale-out_.
        
4. **Multi-Site / Active-Active**
    
    - El modo Dios (y el más caro).
        
    - Tienes la infraestructura corriendo al **100% de capacidad en múltiples regiones** y ambas atienden tráfico de usuarios al mismo tiempo (usando Route 53).
        
    - **RPO y RTO cercanos a CERO**.