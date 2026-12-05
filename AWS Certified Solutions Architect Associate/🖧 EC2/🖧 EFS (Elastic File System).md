> 💡 Concepto: Es un "Google Drive" para tus servidores Linux. Un sistema de archivos en red (NFS) que crece automáticamente y se comparte entre cientos de máquinas.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Regional (Tus datos viven en múltiples AZs automáticamente).
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Shared Storage:** Se conecta a 1000s de instancias EC2 al mismo tiempo.
	- [ ] **Multi-AZ:** Sobrevive si se cae una zona completa (ojo: **EFS One Zone** vive en 1 sola AZ, más barato pero no sobrevive).
	- [ ] **NFSv4:** Protocolo que usa (Network File System).
	- [ ] **Storage Tiers (IA):** Mueve archivos viejos a "Infrequent Access" para ahorrar dinero (Lifecycle policies).
	- [ ] **Storage Classes:** 3 sabores: **Standard** (lo que usas seguido), **Infrequent Access (IA)** (casi no lo tocas) y **Archive** (unas pocas veces al año, el más barato; requiere Elastic throughput). Lifecycle mueve los archivos entre ellas.
	- [ ] **File System Types:** **Regional** (Multi-AZ, el default) vs **One Zone** (1 AZ, más barato, para dev/test o data que puedes recrear).

☠️ La Trampa (Exam Hint):

Funciona **SOLO con LINUX** (POSIX). Si la pregunta dice "Windows", la respuesta es **FSx**, nunca EFS.  
Es más caro que EBS (x3), pero pagas solo por lo que usas (no pre-aprovisionas gigas).

---
🔗 **Fuentes**
- [What is Amazon Elastic File System? (EFS User Guide)](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)
- [Amazon EFS FAQs](https://aws.amazon.com/efs/faq/)
- [Features of Amazon EFS: file system types y storage classes](https://docs.aws.amazon.com/efs/latest/ug/features.html)
- [Introducing Lower Cost One Zone Storage Classes for Amazon EFS](https://aws.amazon.com/about-aws/whats-new/2021/03/introducing-amazon-elastic-file-system-lower-cost-one-zone-storage-classes/)
