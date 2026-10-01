> 💡 Concepto: Algunos conceptos adicionales de EKS a considerar

- 🔑 **Keywords (Gatillos)**
	- [ ] **Nodes types -** Existen distintos tipo de nodes que se usan con EKS;
		- **Managed Node Groups -** Crea y maneja los nodes por ti, son parte de un ASG manejado por EKS y soportan On-Demand ó Spot instances.
		- **Self-Managed Nodes -** Nodes creados por ti y registrado en el EKS cluster y manejados por un ASG, puedes usar AMI’s pre-armadas o la tuya propia y también soportan On-Demand ó Spot instances.
		- **AWS Fargate -** Sin necesidad de mantenimiento, no hay manejo de nodes.
	- [ ] **ECS differences -** En este caso en lugar de “tasks” se usa “pods”, en lugar de “EC2 instance/Fargate” se usa “Worker nodes”.

☠️ La Trampa (Exam Hint):

- Usaremos ECS cuando no queremos involucrarnos con kubernetes y preferimos la opción simple de AWS, de lo contrario EKS nos ayuda cuando necesitamos trabajar con otro tipo de nube o cuando ya lo usábamos.