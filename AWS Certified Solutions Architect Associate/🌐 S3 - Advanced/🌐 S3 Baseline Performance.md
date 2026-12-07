> 💡 Concepto: El rendimiento de partida para los buckets de S3

- ㊙ Conceptos **(Concepts)**
	- [ ] ⬇️**GET/HEAD**: Son conceptos de request methods para HTTP;
		- **GET**: Pide un recurso especifico de la pagina.
		- **HEAD:** Muy similar a GET pero el recurso lo obtienes sin “respond body”
	- [ ] ⬆️ **PUT/COPY/POST/DELETE:** Son conceptos de request methods para HTTP;
		- **PUT:** Reemplaza el recurso solicitado con el “request content”.
		- **COPY:** Copia el recurso especificado.
		- **POST:** Invoca a una entidad al recurso especifico normalmente causando cambios en el estado o efectos secundarios en el servidor.
		- **DELETE:** Borra el recurso especificado.
- 🔑 **Keywords (Gatillos)**
	- [ ] **The 35-55 Rule (ahora 35-110):** Por cada prefijo se pueden realizar 3,500 PUT y 11,000 GET por segundo (antes eran 5,500 GET, AWS lo subió en nov 2026)
	- [ ] **Prefix:** Es todo lo que se encuentra entre el bucket y el objeto (el PATH básicamente).
	- [ ] **Multi-Part upload:** Divide y vencerás, para subir un archivo de forma rápida conviertes el archivo grande en archivos pequeños y posteriormente los subes para regresar al tamaño original.
	- [ ] **S3 Transfer Acceleration:** El mirror de la nube, transfiere tu archivo desde una localización lejana hacia una edge location de CloudFront cercana al usuario y posteriormente ese servidor lo reenvía a tu localización por una red privada.
	- [ ] **S3 Byte-Range Fetches:** Es la version de descarga de Multi-Part upload, permite descargar archivos de forma optimizada con divide y vencerás. Ademas permite descargar pedazos específicos del archivo.

☠️ La Trampa (Exam Hint):

- **Multi-Part Upload:** Se recomienda para archivos arriba de 100 MB y se debe usar para archivos arriba de 5 GB.
- **S3 Transfer Acceleration:** Admite subir archivos con “Multi-Part Upload”
- **Más prefijos = más velocidad:** El límite es **por prefijo**, así que repartir las peticiones en muchos prefijos deja que S3 las atienda en paralelo (ojo: solo acomodar carpetas no sube el límite por sí solo, lo que cuenta es repartir las peticiones).

---
🔗 **Fuentes**
- [Best practices design patterns: optimizing Amazon S3 performance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html)
- [Amazon S3 increases the read request rate for general purpose buckets by up to 2x](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-increases-read-request-rate/)
- [Performance guidelines for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html)
- [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)
- [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html)
- [Configuring fast, secure file transfers using Amazon S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html)
