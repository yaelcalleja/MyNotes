> 💡 Concepto: Ejecuta tu código sin necesidad de crear un servidor para ello (Serverless).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Timer needed -** Cuando usemos lambda para ejecutar cualquier código tenemos que considerar que lambda no puede durar más de 30 min ejecutándose (antes eran 15 min; el examen todavía puede decir 15).
	- [ ] **On demand feature -** Solo se ejecutará (y pagarás) cuando lambda sea invocado, de otra forma no se mantendrá en ejecución (principal diferencia con una instancia EC2).
	- [ ] **Benefits -** Integrado a los distintos servicios de AWS, con capacidad de correr muchos lenguajes de programación, fácil de monitorear con CloudWatch, fácil obtención de mayores recursos por función.
	- [ ] **Reserved Concurrency -** Le dices el límite de funciones lambda a AWS y funcionará como una válvula de presión frente a tus apps, limitando la cantidad de funciones disponibles.
	- [ ] **Provisioned Concurrency -** Le pides a AWS que siempre tenga lista una cantidad de funciones Lambda para lo que sea necesario y así evitas el cold start
	- [ ] **Snap Start -** Mejora el rendimiento de nuestras funciones que usen los lenguajes nativos (python, java y .NET) realizando un pre inicio de nuestra app para evitar ese tiempo de ejecución.

☠️ La Trampa (Exam Hint):

- Si tu app requiere más de 30 min de ejecución (15 min en preguntas viejas), entonces Lambda **NO** es la solución.
- Si tu app requiere arriba de 10 GB para su ejecución, entonces Lambda **NO** es la solución.
- Si tu app necesita de un archivo mayor a 10 GB, entonces Lambda **NO** es la solución.
- **Concurrencia:** Por default **1,000 ejecuciones simultáneas por región** (compartidas entre todas tus funciones). Si se acaban → **throttling**. Por eso existe la Reserved Concurrency.
- **Lambda dentro de una VPC:** Para salir a internet necesita una subnet privada con **NAT Gateway**; ponerla en una subnet pública NO le da internet.
- **Memoria = CPU:** Configuras de **128 MB a 10,240 MB**, y el CPU crece en proporción a la memoria (más RAM = más rápida).

---
🔗 **Fuentes**
- [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)
- [Configure Lambda function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)
- [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)
- [Understanding Lambda function scaling](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html)
- [Enable internet access for VPC-connected Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html)
- [Configure Lambda function memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html)
