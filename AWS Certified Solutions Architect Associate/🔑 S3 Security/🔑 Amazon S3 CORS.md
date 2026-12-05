> 💡 Concepto: De las siglas “Cross-Origin Resource Sharing”, hace referencia a el permiso de hacer peticiones HTTP(s) a un bucket, es decir, desde que “origen” tiene permitido realizar dichas peticiones

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Origin -** scheme (protocol) + host (domain) + port
	- [ ] **El teléfono descompuesto -** Si necesitamos un archivo de un bucket que al mismo tiempo ese archivo necesita otro archivo de otro origen, entonces permitimos adquirir ese objeto solo desde el origen del primer bucket y no intentando conseguirlo directamente desde la URL
	- [ ] **Header-dependent -** La información que requieren los CORS, se realizan desde los headers.
	- [ ] **CORS configuration** - El CORS tiene su propio apartado independiente llamado **CORS Configuration** (que es un archivo JSON exclusivo para reglas de orígenes).

☠️ La Trampa (Exam Hint):

Si un cliente hace una cross-origin request a nuestro S3 bucket, tenemos que habilitar los CORS headers correctos.

- Se puede habilitar desde orígenes específicos.
- O se puede habilitar para todos los orígenes (*).

Si una pregunta menciona que la página web carga bien el texto, pero no cargan las imágenes, los videos o las fuentes tipográficas, y el desarrollador ve un error en la consola del navegador... la respuesta correcta es el 99% de las veces **Habilitar CORS en el bucket de destino**.

---
🔗 **Fuentes**
- [Using cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html)
- [Elements of a CORS configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html)
