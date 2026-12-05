> 💡 Concepto: La computadora de amazon para tu servicio

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global
	- [x] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **EC2** - Compute / Resizable Capacity
	- [ ] **EBS** - Almacenamiento en virtual drives
	- [ ] **ELB** - High Availability / Distribute Traffic.
	- [ ] **ASG** - Auto-scaling groups

☠️ La Trampa (Exam Hint):

**STOP** vs **TERMINATE**: En Stop, no pagas cómputo (CPU), pero conservas los discos (EBS). En Terminate, borras la VM y (por default) también se borra el disco raíz. **Hibernate** guarda la RAM en el disco duro y REQUIERE que el disco raíz esté encriptado.

---
🔗 **Fuentes**
- [Amazon EC2 instance state changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html)
- [Prerequisites for EC2 instance hibernation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html)
- [Regions and Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html)
