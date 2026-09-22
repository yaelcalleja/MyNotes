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