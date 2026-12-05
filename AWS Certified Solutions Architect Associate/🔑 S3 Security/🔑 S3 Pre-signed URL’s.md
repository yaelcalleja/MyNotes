> 💡 Concepto: Permiso momentáneo para realizar una action dentro de un bucket privado para alguien fuera de AWS.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Security friendly -** Para evitar que un bucket sea expuesto y que cualquiera pueda modificar el contenido, a quien **necesites** que haga algo dentro, le das una pre-signed URL y listo.
	- [ ] **Expiration -** En la consola de 1 a 720 min y en CLI máximo 168 horas con 3600 secs como default. Si la creaste con credenciales temporales (rol/STS), expira cuando expiren esas credenciales aunque hayas puesto más tiempo.

☠️ La Trampa (Exam Hint):

- Pre-signed URL **no es magia que salta la seguridad**. La URL _hereda_ los permisos exactos de la persona (o rol) que la generó en el momento en que se usa. Si el creador no tiene permiso, el que le dé clic al link recibirá un hermoso error 403 Access Denied.
- Tu empresa hace un clon de YouTube y los usuarios necesitan subir videos pesados de 5GB.
	- Si el video pasa por tu servidor web (EC2) y luego a S3, vas a saturar la red de tu servidor y costará carísimo. La solución de arquitectura es que tu servidor web genere una **Pre-signed URL para subir (PUT request)**. Así, el usuario sube el archivo _directamente_ a S3 saltándose tu servidor web, de forma segura.
- Si te piden compartir un _solo archivo_ directo de tu bucket, usas **S3 Pre-signed URL**. Si te piden compartir contenido que necesita cargarse rápido en todo el mundo usando una CDN (caché), la respuesta es **CloudFront Signed URL**; si necesitas dar acceso a _múltiples archivos a la vez_, son **CloudFront Signed Cookies**. (Son primas hermanas, pero no son lo mismo).

---
🔗 **Fuentes**
- [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)
- [AWS CLI: aws s3 presign](https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html)
- [Decide to use signed URLs or signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-choosing-signed-urls-cookies.html)
