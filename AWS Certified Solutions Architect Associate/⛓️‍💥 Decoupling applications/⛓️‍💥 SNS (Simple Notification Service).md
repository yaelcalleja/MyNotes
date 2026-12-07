> 💡 Concepto: Ahora el mensaje es enviado a las zonas que se requieren sin que tengan que hacer un pull.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Subscription like -** Es como tener la campanita de YouTube donde una persona sube un vídeo y you tube se encarga de avisar a cada suscriptor. YouTube es SNS, el youtuber el “event producer” y los suscriptores los “event receivers”.
	- [ ] **Famous Youtuber -** SNS nos permite tener hasta 12,500,000 suscriptores a un tópico en SNS y con un límite de 100,000 tópicos.
	- [ ] **No harassment -** Para evitar que los mensajes que envías sean invasivos, se puede colocar un filtro de cuales mensajes enviar a quién.

☠️ La Trampa (Exam Hint):

- **El chalan -** Se suele usar arquitecturas donde el SNS recibe el mensaje y lo manda a un SQS para que todos lo puedan recibir y que cada quién, cuando lo necesite, le haga pull desde SQS.

---
🔗 **Fuentes**
- [Amazon Simple Notification Service endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/sns.html)
