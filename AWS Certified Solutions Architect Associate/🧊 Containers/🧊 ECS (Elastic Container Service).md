> 💡 Concepto: El administrador de contenedores dentro de AWS, su función es ayudar a que tus contenedores estén listos para funcionar y desplegarse en la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **EC2 Launch Type -** Tienes tus contenedores desplegados en infraestructura EC2 (la cual tienes que proveer y mantener tú) y ECS Task (Servicio de ECS) dentro de esa misma instancia, se encargará de lanzar o detener dichos contenedores por ti.
	- [ ] **Fargate Launch Type -** En este servicio no te preocuparás de tener la infraestructura EC2, ECS task calculará lo que consumirá de CPU y memoria tu contenedor y simplemente lo lanzará y sin necesidad de EC2 (Serverless).

☠️ La Trampa (Exam Hint):

- Cuando el examen hable de tener dos (o más) contenedores en una misma instancia EC2 pero con permisos de red diferentes (cada task con su propia ENI y Security Group) pensamos en configurar la Task Definition para usar el **Network Mode: awsvpc**. Si los permisos son de IAM (uno lee S3 y otro no), eso va en el **ECS Task Role** de cada task.

---
🔗 **Fuentes**
- [Allocate a network interface for an Amazon ECS task](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking-awsvpc.html)
- [Amazon ECS task IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html)
