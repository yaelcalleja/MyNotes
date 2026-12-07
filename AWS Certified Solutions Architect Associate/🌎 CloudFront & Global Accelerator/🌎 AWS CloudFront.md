> 💡 Concepto: Un repartidor que lleva la data de tu nube a todo el mundo de forma rápida.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Cache -** Almacena el contenido de tu nube en memoria cache dentro de las distintas edge locations.
	- [ ] **CDN delivery -** Si alguien quiere algo de tus servicios, pero tu localización esta al otro lado del mundo, no te preocupes, CloudFront lleva ese algo a las edge location mas cercanas de quien lo requiere.
	- [ ] **DDOS killer -** CloudFront viene con Shield y AWS Web Application Firewall, que nos ayuda a filtrar y prevenir los ataques del tipo DDOS.
	- [ ] **ARP like -** Similar al funcionamiento de los mensajes de ARP de los switches, la primera vez que alguien pide información a tu cloud front, no lo tendrá por lo que ira al origen y lo pedirá, posterior a ello lo guarda en su memoria cache local y también da la información al requisitor, así la próxima vez que alguien pida esa información, tu CloudFront ya la tiene a la mano.
	- [ ] **OAC (Origin Access Control) -** Se configura en la Bucket Policy de S3 para obligar a que el tráfico SOLO pueda entrar si viene desde CloudFront, bloqueando los accesos directos al bucket

☠️ La Trampa (Exam Hint):

- Cuando en el examen mencionan Content Delivery Network (CDN) debemos pensar en CloudFront
- Para obligar a CloudFront a borrar el caché viejo y jalar el nuevo archivo inmediatamente, tienes que hacer una **Cache Invalidation** (Invalidación de caché). Ojo: AWS te cobra dinero por hacer esto frecuentemente, así que en la vida real es mejor ponerle nombres distintos a las versiones de tus archivos (ej. `logo-v2.png`).

---
🔗 **Fuentes**
- [Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [Pay for file invalidation](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PayingForInvalidation.html)
