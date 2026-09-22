> 💡 Concepto: Es un "Google Drive" para tus servidores Linux. Un sistema de archivos en red (NFS) que crece automáticamente y se comparte entre cientos de máquinas.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Regional (Tus datos viven en múltiples AZs automáticamente).
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Shared Storage:** Se conecta a 1000s de instancias EC2 al mismo tiempo.
	- [ ] **Multi-AZ:** Sobrevive si se cae una zona completa.
	- [ ] **NFSv4:** Protocolo que usa (Network File System).
	- [ ] **Storage Tiers (IA):** Mueve archivos viejos a "Infrequent Access" para ahorrar dinero (Lifecycle policies).

☠️ La Trampa (Exam Hint):

Funciona **SOLO con LINUX** (POSIX). Si la pregunta dice "Windows", la respuesta es **FSx**, nunca EFS.  
Es más caro que EBS (x3), pero pagas solo por lo que usas (no pre-aprovisionas gigas).