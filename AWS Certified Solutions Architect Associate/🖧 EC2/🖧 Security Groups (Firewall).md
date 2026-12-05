> 💡 Concepto: El cadenero virtual de tu instancia. Controla el tráfico a nivel de ENI (tarjeta de red).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Regional (VPC Scooped)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Stateful:** Si dejas entrar tráfico (Inbound), la respuesta (Outbound) sale automática.
	- [ ] **Allow Rules Only:** Solo puedes decir "Permitir", no puedes poner reglas de "Denegar" explícitas.
	- [ ] **Port 22 (SSH):** Para administrar Linux.
	- [ ] **Port 3389 (RDP):** Para administrar Windows.

☠️ La Trampa (Exam Hint):

Si da **Time Out**, es culpa del Security Group (casi siempre; también revisa NACL y route table).  
Si da **Connection Refused**, el tráfico llegó pero la app falló (no es culpa del SG).

---
🔗 **Fuentes**
- [Control traffic to your AWS resources using security groups (VPC User Guide)](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html)
- [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)
- [Compare security groups and network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html)
- [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html)
- [Troubleshoot issues connecting to your Amazon EC2 Linux instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html)
