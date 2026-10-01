> 💡 Concepto: Un servicio de cluster para tus Hadoop (Big Data) para analizar y procesar MUCHA data-

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **EC2 instances? -** Los clusters de EMR pueden ser cientos de instancias EC2.
	- [ ] **Benefits -** Viene adaptado para manejar Apache Spark, HBase, Presto, Flink, etc. Tu no tienes que preocuparte por la configuración o lo provisionado EMR se ocupa de ello. Y viene con Auto-scaling y Spot Instances incluidas.
	- [ ] **Nodes structure -** EMR tiene una estructura construida en nodos, en donde el **Master Node** se encarga de manejar el cluster, coordinarlo y cuidar la salud de los mismos, el **Core Node** que se encarga de correr tareas y almacenar data y finalmente los **Tasks Nodes** que solo corren tareas más no almacenan nada.
	- [ ] **Purchasing options -** En este caso al correr en instancias existen posibilidad de compras similares, **On-Demand** par casos de pagar por lo que uses, **Reserved** para ahorrar dinero pero reservas las intancias por mínimo 1 año y las **Spot Instances** para ahorrar muchísimo dinero pero con el riesgo de quedarte sin las instancias.

☠️ La Trampa (Exam Hint):

- Si en el examen necesitas hacer data processing, machine learning, web indexing, big data, etc, usando hadoop entonces EMR es la opción.