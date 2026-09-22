> 💡 Concepto: El cadenero virtual de tu instancia. Controla el tráfico a nivel de ENI (tarjeta de red).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (VPC Scooped)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Stateful:** Si dejas entrar tráfico (Inbound), la respuesta (Outbound) sale automática.
	- [ ] **Allow Rules Only:** Solo puedes decir "Permitir", no puedes poner reglas de "Denegar" explícitas.
	- [ ] **Port 22 (SSH):** Para administrar Linux.
	- [ ] **Port 3389 (RDP):** Para administrar Windows.

☠️ La Trampa (Exam Hint):

Si da **Time Out**, es culpa del Security Group.  
Si da **Connection Refused**, el tráfico llegó pero la app falló (no es culpa del SG).