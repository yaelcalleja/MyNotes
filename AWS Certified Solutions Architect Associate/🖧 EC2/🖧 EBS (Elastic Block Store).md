> 💡 Concepto: Es una memoria USB virtual (Disco de Red) que conectas a tu instancia. Guarda tus datos aunque apagues el servidor.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Single Instance:** Se conecta a 1 sola instancia a la vez (CCNA style).
	- [ ] **Persistent:** La data no se pierde al hacer Stop.
	- [ ] **Detachable:** Se puede desconectar y mover a otra instancia (mismo AZ).

☠️ La Trampa (Exam Hint):

Por defecto, el disco raíz se borra si haces **Terminate** a la instancia (opción "Delete on Termination").

> Al ser un Network Drive, tiene un poco de latencia (no es hardware físico pegado al CPU).