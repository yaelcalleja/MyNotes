> 💡 Concepto: Algunos conceptos a considerar de ECS que no se mencionan en la nota principal.

- 🔑 **Keywords (Gatillos)**
	- [ ] **IAM necessary -** Como ECS interactuará con distintos servicios de AWS necesitamos asignarle roles dependiendo de las necesidades;
		- **EC2 Instance Profile Role -** Le da permiso al servidor EC2 para "hablar" con el clúster de ECS, descargar las imágenes desde ECR y enviar métricas básicas. _**No le da permisos a tu aplicación.**_
		- **ECS Task Execution Role -** Le da permiso a ECS para hacer "pull" a la imagen de Docker desde Amazon ECR y para crear los flujos de logs en Amazon CloudWatch.
		- **ECS Task Role -** Si tu código de Python/Node.js que vive dentro del contenedor necesita leer un archivo de S3 o escribir en DynamoDB, los permisos van aquí.
	- [ ] **EFS Teammate -** Para que la data que se genera con el contenedor sea persistente, usaremos EFS para que dicha información sea guardada y no se pierda al “apagar” el contenedor.
	- [ ] **Port conflict -** En ocasiones querremos desplegar más de un solo contenedor dentro de nuestras instancias, sin embargo, la gran mayoría de las veces querrás que todos se comuniquen por el puerto 80 y eso sería conflictivo porque solo se puede asignar un puerto 80 a un docker, ahí ALB entra a solucionar tomando el puerto 80 para el y colocando un puerto aleatorio a cada docker (Como el NAT de redes).
	- [ ] **ECS Service Auto Scaling vs EC2 Auto Scaling -** Cuando hablamos de Service Auto Scaling nos referimos a escalar la cantidad de contenedores ejecutándose y Auto Scaling por si solo es escalar la cantidad de estancias.

---
🔗 **Fuentes**
- [Amazon ECS task IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html)
