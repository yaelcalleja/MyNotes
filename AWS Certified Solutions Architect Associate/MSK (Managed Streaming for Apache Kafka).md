> 💡 Concepto: Kafka es la alternativa al servicio Kinesis de AWS y este servicio en específico (MSK) es poder tener esa alternativa manejada por AWS

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **AWS Fully Managed -** Te permite crear, actualizar y borrar clusters. MSK crea y maneja Kafka brokers nodes y Zookeepers nodes por ti. La data se almacena en EBS volumes por el tiempo que tu quieras.
	- [ ] **MSK Serverless -** Es una opción por parte de MSK para no manejar la capacidad de los clusteres y correr Apache Kafka, MSK proporcionará los recursos y escalara la capacidad y la memoria automáticamente.
	- [ ] **MSK vs Kinesis Data Streams -** En este servicio podemos escalar 10 MB por mensaje (en kinesis el limite es 1 MB), solo se puede añadir particiones a un topic.
	- [ ] **MSK Consumers -** Amazon Managed Service for Apache Flink, AWS Glue Streaming ETL jobs, Lambda o tu aplicación corriendo en EC2, ECS o EKS.

☠️ La Trampa (Exam Hint):

- Cuando se menciona un servicio para correr Kafka de forma fácil en AWS pensamos en MSK.