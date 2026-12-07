> 💡 Concepto: Es la **Memoria RAM** de tu arquitectura. Una base de datos en memoria (In-Memory) que responde en **microsegundos** para que no tengas que ir al disco duro (RDS) cada vez.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 **VPC Locked:** Vive dentro de tu VPC. **NO tiene IP Pública**. (Solo accesible desde EC2/Lambda internas).
- 🔑 **Keywords (Gatillos)**
	- [ ] **Sub-millisecond latency:** Si lees esto, la respuesta es ElastiCache.
	- [ ] **Database Offloading:** Quitarle carga de lectura a la base de datos.
	- [ ] **Redis (o Valkey, su fork open source que hoy también ofrece ElastiCache):** El "Inteligente" (Gaming, Leaderboards, Mapas, Persistencia, Auth).
	- [ ] **Memcached:** El "Fuerte" (Simple string store, Multithreaded, Volátil).

☠️ La Trampa (Exam Hint):

El examen tratará de confundirte entre Redis y Memcached.**Regla:** Si necesitas **Alta Disponibilidad (Multi-AZ)**, **Backups** o **Password (Auth)** → Usa **Redis**.  
Memcached es puro músculo tonto: si se apaga, pierde todo.

---
🔗 **Fuentes**
- [What is Amazon ElastiCache?](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html)
