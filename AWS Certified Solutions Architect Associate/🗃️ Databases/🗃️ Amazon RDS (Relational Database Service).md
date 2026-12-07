> 💡 Concepto: Servicio gestionado para bases de datos SQL. Tú te enfocas en el esquema y los datos; AWS se encarga de la infraestructura (Updates, Backups, Parches).

🏆 **Beneficios (vs. DB en EC2)**

- [ ] 🛠️ **Automated Patching:** El SO se actualiza solo.
- [ ] 📸 **Backups:** Continuos y automáticos (Point-in-time restore).
- [ ] 📊 **Monitoring:** Dashboards integrados con CloudWatch.
- [ ] 🧱 **Storage Auto Scaling:** Si te quedas sin espacio, crece solo (tú pones el límite máximo).
- [ ] 🏗️ **Multi-AZ:** Para sobrevivir si se cae una zona.

🐬 **Motores Soportados (Engines)**

- PostgreSQL
- MySQL
- MariaDB
- Oracle
- Microsoft SQL Server
- IBM Db2
- **Aurora** (El rey, compatible con MySQL/Postgres).

☠️ La Trampa (Exam Hint):

- **NO TIENE SSH:** Como es un servicio gestionado, **nunca** puedes entrar por consola al servidor. Si necesitas SSH, debes usar EC2. (Única excepción: **RDS Custom**, solo para Oracle y SQL Server, sí te deja entrar al sistema operativo).
- **Multi-AZ vs Read Replicas:**
	- **Multi-AZ:** Es **Síncrono** (Sync). Se usa para **Disaster Recovery** (Alta Disponibilidad).
	- **Read Replicas:** Es **Asíncrono** (Async). Se usa para **Escalabilidad** (Mejorar rendimiento de lectura).
- **RDS Proxy:** Pool de conexiones compartidas. Si muchas Lambdas (o picos de tráfico) saturan la base con conexiones, o quieres failovers más rápidos → **RDS Proxy**.
- **Cifrar una DB que ya existe:** No se puede activar después. Sacas un **snapshot**, haces una **copia cifrada** del snapshot y restauras una DB nueva desde ella.

---
🔗 **Fuentes**
- [Amazon RDS Custom](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-custom.html)
- [Amazon RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)
- [Encrypting Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html)
