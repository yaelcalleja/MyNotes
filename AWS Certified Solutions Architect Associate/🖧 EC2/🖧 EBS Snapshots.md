> 💡 Concepto: Es una "foto" (Backup) de tu disco en un momento exacto. Técnicamente viven en S3 (aunque no los veas ahí).

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Archive Tier:** Barato (-75%), pero tardas **24-72 hrs** en recuperarlo.
	- [ ] **Recycle Bin:** Papelera de reciclaje (Retención 1 día a 1 año) por si borras por error.
	- [ ] **FSR (Fast Snapshot Restore):** Elimina la latencia del primer uso (Cuesta extra, pero es inmediato).
	- [ ] **Data Consistency:** Se recomienda hacer **Detach** o **Stop** antes de la foto (aunque no es obligatorio) para que los datos no salgan corruptos.

☠️ La Trampa (Exam Hint):

Los Snapshots son **Incrementales** (solo guardan los cambios = ahorran espacio).

> Para mover un volumen de us-east-1a a us-east-1b (o a otra Región), A FUERZA tienes que hacer Snapshot -> Crear Volumen nuevo desde Snapshots.