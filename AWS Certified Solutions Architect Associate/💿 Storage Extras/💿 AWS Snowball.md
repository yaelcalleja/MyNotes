> 💡 Concepto: La embajada para sacar o meter tu data desde AWS, dispositivos de almacenamiento portables especializados en la migración de data. Ojo: desde el 7 nov 2025 ya NO está disponible para clientes nuevos (AWS recomienda DataSync o Data Transfer Terminal).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
    
	- [ ] **Petabyter -** Es capaz de migrar petabytes de data.
	- [ ] **Snowball Edge Storage Optimized -** Puede almacenar 210 TB (SSD).
	- [ ] **Snowball Edge Compute optimized -** Puede almacenar 28 TB (SSD).
	- [ ] **Transfer Time -**
    
	|   |   |   |   |
	|---|---|---|---|
	|||Time to transfer||
	||100 Mbps|1 Gbps|10 Gbps|
	|10 tb|12 dias|30 horas|3 horas|
	|100 tb|124 dias|12 dias|30 horas|
	|1 pb|3 annos|124 dias|12 dias|
    
	- [ ] **Use me instead -** El uso es simple, en lugar de enviar tu data a un bucket por ejemplo por medio de la red (que es tardado), AWS te envia tu dispositivo Snowball ,pones tu data en el dispositivo Snowball, lo reenvías de regreso y AWS se encarga de subir esa información directamente a tu S3.
	- [ ] **Edge helper -** Necesitas usar los servicios de AWS pero tu localización no esta dentro de las localizaciones de los servidores de AWS? No te preocupes, Snowball Edge corre EC2 y Lambda en el propio dispositivo (sin internet) para procesar tu data ahí mismo (barcos, fábricas remotas) y luego la regresas a AWS

☠️ La Trampa (Exam Hint):

NO puedes usar Snowball directamente para la familia glacier, para poder usarle necesitamos que vaya a un S3 bucket primero, crearle un lifecycle rule al bucket y que gracias a esta policy mueva la data a glacier.

---
🔗 **Fuentes**
- [AWS Snowball Edge availability change (Snowball Edge Developer Guide)](https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html)
- [AWS Snowball Edge device hardware information](https://docs.aws.amazon.com/snowball/latest/developer-guide/device-differences.html)
- [AWS Snowball FAQs](https://aws.amazon.com/snowball/faqs/)
- [Jobs to import data into Amazon S3 using a Snowball Edge device](https://docs.aws.amazon.com/snowball/latest/developer-guide/importtype.html)
- [Using AWS Snowball to migrate data to Amazon S3 Glacier for long-term storage](https://aws.amazon.com/blogs/storage/using-aws-snowball-to-migrate-data-to-amazon-s3-glacier-for-long-term-storage)
