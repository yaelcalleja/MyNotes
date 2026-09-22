> 💡 Concepto: Es un disco físico conectado directamente al hardware del servidor (No es por red como el EBS). Es como el SSD soldado a la placa base.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global
	- [ ] 🔒 AZ Locked
	- [x] 💻 **Host Locked** (Atado al servidor físico específico)
- 🔑 **Keywords (Gatillos)**
	- [ ] **High I/O & IOPS:** Rendimiento extremo (Millones de IOPS). Más rápido que cualquier EBS.
	- [ ] **Ephemeral:** Temporal.
	- [ ] **Buffer / Cache / Scratch Data:** Usos ideales (datos que no importa si se pierden).
	- [ ] **No Re-sizable:** No puedes cambiarle el tamaño "en caliente". Lo que compras es lo que hay.

☠️ La Trampa (Exam Hint):

> La data es EFÍMERA (Ephemeral).  
> Sobrevive a un Reboot (reinicio), pero MUERE irremediablemente si haces Stop o Terminate. Si el disco físico falla, pierdes todo.