> 💡 Concepto: Es una memoria USB virtual (Disco de Red) que conectas a tu instancia. Guarda tus datos aunque apagues el servidor.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Single Instance:** Se conecta a 1 sola instancia a la vez (CCNA style). Excepción: **Multi-Attach** (solo Provisioned IOPS: io1/io2).
	- [ ] **Persistent:** La data no se pierde al hacer Stop.
	- [ ] **Detachable:** Se puede desconectar y mover a otra instancia (mismo AZ).

☠️ La Trampa (Exam Hint):

Por defecto, el disco raíz se borra si haces **Terminate** a la instancia (opción "Delete on Termination").

> Al ser un Network Drive, tiene un poco de latencia (no es hardware físico pegado al CPU).

---
🔗 **Fuentes**
- [Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes.html)
- [Attach an EBS volume to multiple EC2 instances using Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html)
- [Preserve data when an instance is terminated](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/preserving-volumes-on-termination.html)
- [Storage options for your Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Storage.html)
- [Instance store temporary block storage for EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html)
