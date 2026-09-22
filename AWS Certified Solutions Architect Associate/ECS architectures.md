> 💡 Concepto: Algunos ejemplos de arquitecturas usualmente usadas para configurar ECS.

- 🔑 **Name - Type**
	- [ ] **ECS task invoked by Event Bridge (Serverless) -** Con esta arquitectura usaremos un bucket S3 que al recibir un objeto lance una alerta por Event-Bridge y este mismo por medio de una regla puede correr ECS Task para que hagan por ejemplo un pull del objeto lo procese y luego este mismo ECS lo almacene en una BD.
	- [ ] **ECS task invoked by Event Bridge Schedule (Serverless) -** Podemos programar para que Event-Bridge dispare cada hora un evento para que ECS task haga un poco de batch processing y posteriormente lo guarde en un bucket S3.
	- [ ] **ECS SQS Queue (Serverless) -** En este caso usaremos ECS service auto scaling para que cada que SQS reciba un mensaje nuestro ECS le asigne una tarea para procesar dicho mensaje
	- [ ] **ECS Intercept Stopped Task using EventBridge -** Por último este nos ayudaría a crear un Event Bridge que indicará cuando nuestros ECS se detuvieron y mandarían una notificación (ej; un email) por SNS a quién le pueda interesar.