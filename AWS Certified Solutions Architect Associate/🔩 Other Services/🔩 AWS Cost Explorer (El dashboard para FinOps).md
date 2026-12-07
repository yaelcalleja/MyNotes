- **¿Qué es?** La herramienta visual de AWS para analizar, entender y graficar cuánto billete te estás gastando en la nube.
    
- **Granularidad:** Te permite ver gastos a nivel mensual, diario y hasta **por hora** (ojo, el nivel por hora se tiene que activar a mano).
    
- **El Superpoder - Forecasting (Predicción):** No solo sirve para llorar por lo que ya gastaste, usa _machine learning_ para predecir tus costos de los próximos 18 meses (con granularidad mensual) basados en tu historial de uso.
    
- **Filtros y Agrupaciones:** Puedes desmenuzar la gráfica por servicio (EC2 vs S3), por región o por cuenta.
    
- **🔥 Clave de Examen - Cost Allocation Tags:** Si quieres desmenuzar el costo por proyecto, centro de costos o departamento en una misma cuenta, **tienes que usar Tags (etiquetas)** en tus recursos y activarlas en la consola de facturación. Es la única forma de saber quién gastó qué.

---
🔗 **Fuentes**
- [Modifying your chart (Cost Explorer)](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-modify.html)
