- **¿Qué es?** Es la solución de nube híbrida donde AWS literalmente te manda un _rack_ de servidores físicos a tu centro de datos (on-premise).
    
- **Experiencia nativa:** Usas la misma consola, las mismas APIs y el mismo stack tecnológico de AWS (EC2, S3, EBS, ECS, EKS) pero corriendo localmente en tu edificio.
    
- **🔥 Clave de Examen - Casos de uso obligatorios:**
    
    - **Low-latency local processing:** Sistemas que requieren respuesta en microsegundos (ej. fábricas, hospitales, telecomunicaciones).
        
    - **Data Residency (Compliance):** Leyes que obligan a que los datos sensibles nunca abandonen las instalaciones físicas de la empresa.
        
- **🔥 Trampa de Examen - Responsabilidad Compartida:**
    
    - **Tu responsabilidad:** Seguridad física (candados, guardias), energía (luz eléctrica) y enfriamiento (aire acondicionado).
        
    - **Responsabilidad de AWS:** Es un servicio _Fully Managed_. AWS se encarga de monitorear, parchar, actualizar y darle mantenimiento al hardware y software de ese _rack_.