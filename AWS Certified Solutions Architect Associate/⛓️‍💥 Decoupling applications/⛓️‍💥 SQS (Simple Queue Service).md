> 💡 Concepto: Maneja las queue’s dentro de AWS buscando ofrecer un espacio donde la información sea llamada como sea requerida.
> 
> - [x] 🌐 Global (Regional)
> - [ ] 🔒 AZ Locked (Atrapado en la Zona)

- 🔑 **Keywords (Gatillos)**
	- [ ] **Queue -** Es una cola de espera, las peticiones que se hacen y que no son procesadas en el momento se mandan a la cola.
	- [ ] **Almacén de mensajes -** Funciona como un almacén para poder recibir mensajes, los “producer” lo dejan en SQS y los “consumer” necesitan hacer un pull (jalar) para recibirlos.
	- [ ] **The biggest small -** Puedes enviar cuantos mensajes que quieras a la queue, pero con un límite de 1024 kb de tamaño cada uno.
	- [ ] **ASG friendly -** Nos permite escalar horizontalmente la cantidad de consumers (por ejemplo instancias EC2) para procesar todos los mensajes.
	- [ ] **DLQ** - Dead Letter Queue es una cola secundaria de SQS que funciona como un espacio para los mensajes que no pudieron ser procesados (usualmente usado con lambda) .
	- [ ] **MRC -** maxReceiveCount es una función de SQS que te permite hacer un límite máximo de intentos, en caso de exceder el máximo de intentos, los mensajes se mandan a una DLQ para evitar una **Poison Pill**.

☠️ La Trampa (Exam Hint):

- Cuando en el examen se habla acerca de una arquitectura frágil, que se satura, que pierde datos cuando hay picos de tráfico, etc. Usualmente estamos hablando de que necesita decouple application e inmediatamente pensamos en SQS.
- Cada mensaje dentro de SQS tiene un timeout, es decir, que cuando alguien jala el mensaje, por ese tiempo de timeout será invisible para los demás, pero al finalizar ese tiempo se regresará a la queue. (Visibility timeout: default **30 s**, máximo **12 h**; si tu proceso tarda más, súbelo o el mensaje se procesa dos veces).
- **FIFO Queue:** Orden estricto y **exactly-once**. Límite de **300 mensajes/s** (3,000 con batching) por API; con high throughput mode sube mucho más. Si el examen pide orden + sin duplicados → FIFO.
- **Long Polling:** El consumer espera hasta **20 s** a que llegue un mensaje en vez de preguntar a lo loco → menos respuestas vacías y menos costo.
- **Retención:** Default **4 días**, máximo **14 días**.

---
🔗 **Fuentes**
- [Amazon SQS message quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html)
- [Amazon SQS FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html)
- [Amazon SQS short and long polling](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html)
