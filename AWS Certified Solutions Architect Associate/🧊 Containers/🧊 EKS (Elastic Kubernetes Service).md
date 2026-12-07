> 💡 Concepto: El orquestador de código abierto para tus contenedores.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Kubernetes -** Código abierto para automatizar el despliegue, escalado y manejo de tu app de contenedores (Usualmente docker).
	- [ ] **EC2 & Fargate -** Similar a ECS se puede desplegar en instancias EC2 y con Fargate (server-less).
	- [ ] **Data Volumes-** Siempre necesitaremos especificar el StorageClass en nuestro EKS cluster:
		- EBS
		- EFS (el único que funciona con Fargate)
		- FSx for Lustre
		- FSx for NetApp ONTAP.

☠️ La Trampa (Exam Hint):

- Usaremos EKS cuando queremos un programa agnóstico (que no esté casado con ninguna compañía cloud).

---
🔗 **Fuentes**
- [Simplify compute management with AWS Fargate (EKS)](https://docs.aws.amazon.com/eks/latest/userguide/fargate.html)
