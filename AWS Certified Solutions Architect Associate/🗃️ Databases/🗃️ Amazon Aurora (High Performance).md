> 💡 Concepto: Motor propietario de AWS. Compatible con MySQL (5x más rápido) y PostgreSQL (3x más rápido). La "Apple" de las bases de datos.

- 🌍 **Tipos de Aurora**
	- [ ] **Aurora Provisioned:** Tú eliges la instancia (ej. `db.r5.large`). Para cargas predecibles.
	- [ ] **Aurora Serverless:** Escala sola basado en demanda. Para cargas impredecibles o poco uso.
	- [ ] **Aurora Global:** Una DB primaria en Virginia y réplicas de lectura en Tokio, Londres, etc. (Latencia < 1 seg).

☠️ La Trampa (Exam Hint):

> Storage: Crece automáticamente en bloques de 10GB hasta 128TB.  
> Resiliencia: Escribe 6 copias de tus datos en 3 AZs.  
> Aurora Endpoints:
> 
> - **Writer Endpoint:** Apunta siempre a la instancia Maestra (Master).
> - **Reader Endpoint:** Balancea las conexiones entre todas las Read Replicas automáticamente.