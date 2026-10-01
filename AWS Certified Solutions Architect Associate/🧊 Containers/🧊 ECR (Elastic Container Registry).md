> 💡 Concepto: Donde viven tus imágenes de Docker dentro de AWS

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Dual -** Pueden ser imágenes públicas o privadas (propias).
	- [ ] **S3 backup -** Todas las imágenes serán respaldadas por S3.
	- [ ] **Requisites: IAM Role -** Para poder usar ECR (pull, push, etc) necesitamos asignar roles en IAM, de lo contrario nos encontraremos con un “permission error”.
	- [ ] **Automated Security -** ECR nos facilita el soporte de un scanner de vulnerabilidad en las imágenes, versionado, image tags, image life-cycle, etc.

☠️ La Trampa (Exam Hint):

- Si escuchamos almacenar imágenes docker en el examen, pensamos de inmediato en ECR