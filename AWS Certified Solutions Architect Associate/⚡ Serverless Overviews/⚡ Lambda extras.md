> 💡 Concepto: Algunos puntos a considerar acerca de las funciones Lambda.

- 🔑 **Keywords (Gatillos)**
	- [ ] **Supported lenguajes:** Node.js, Python, Java, C# (.NET Core) / Powershell, Ruby, Custom Runtime API (ej. Go o Rust)
	- [ ] **Lambda@Edge -** Permite que lambda ejecute sus funciones en sitios Edge modificando así 4 puntos del viaje de la petición; Viewer request, Origin request, Origin response y viewer response. **Tiene que ser estrictamente en python o Node.js** y aplica todo lo de la función a los edge cases a los que está configurado.
	- [ ] **CloudFront Function -** Ayuda a realizar funciones mínimas que no requieran mucho poder como lo tiene lambda@edge pero que a la par nos permita realiza cambios en las edge locations. Solo en **Viewer request/response** y en JavaScript.
	- [ ] **Container option -** Se puede usar igualmente para correr contenedores Docker pero es preferible ECS / Fargate.
	- [ ] **Lambda integrations -** Algunos de los más importantes son; API gateway, Kinesis, Dynamo DB, S3, CloudFront, CloudWatch Events EventBridge, ClaudWatch Logs, SNS, SQS, cognito, entre otros.
	- [ ] **Cold Start -** Cada que se invoca una función se descarga el código de tus servidores, se levanta el motor de ejecución y se ejecuta cualquier código de inicialización, a este pequeño congelamiento se le conoce como **Cold Start**. Una vez que la función atiende la petición, se queda "caliente" (activa) por un rato, esperando nuevas peticiones para procesarlas casi instantáneamente.
	- [ ] **DB tea**m**mate -** Podemos usar lambda con nuestras bases de datos RDS para procesar por data events provenientes de tu DB

---
🔗 **Fuentes**
- [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)
- [Differences between CloudFront Functions and Lambda@Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html)
