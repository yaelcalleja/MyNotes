> 💡 Concepto: Un informador que firmó un tratado de privacidad contigo para enviar información que necesitas sobre tus logs de tu EC2 machine a CloudWatch.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **The agent -** Por temas de privacidad, CloudWatch no recibirá logs de tu máquina EC2. Para ello se inventó este servicio para que entre dentro de tu máquinas y haga un “push” de los logs files que tu quieres tener en CloudWatch.
	- [ ] **The duo -** Para este servicio existen dos opciones de agentes, uno siendo el CloudWatch Logs Agent (un poco anticuado, útil para solo enviar los logs a CloudWatch Logs) y CloudWatch Unified Agent (El más actualizado y con capacidad de recolectar métricas adicionales como RAM, procesos, etc + Lo que ya hace Log Agents)
	- [ ] **Available Metrics -** Conectado a tus instancias EC2 puede recabar CPU, Disk Metrics, RAM, Netstat (Networking), Processes, Swap space e información Out of the box como CPU, Network, Disk.

☠️ La Trampa (Exam Hint):

- Es importante recalcar que AWS solo te brindará los básicos; uso de CPU, tráfico de red, lectura y escritura de discos, revisión de estado, etc. Pero por privacidad no te dará métricas que sean de datos delicados por ejemplo; Uso de memoria RAM, espacio libre en el disco duro, cantidad de usuarios logueados en tu app, etc. Esto es válido y se puede medir pero solo incluyéndolo con CloudWatch Agent.