> 💡 Concepto: Es la "ISO" del mundo cloud. Contiene el Sistema Operativo + Tus aplicaciones ya instaladas.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Golden Image:** Tu propia AMI con todo el software instalado. (Ventaja: **Faster Boot Time** / Arranque rápido, porque no tienes que instalar nada al prender).
	- [ ] **Marketplace AMI:** Imágenes vendidas por terceros (Ej. firewall Fortinet, CIS Hardened Linux).
	- [ ] **Launch Permissions:** Puedes compartir tu AMI con otra cuenta de AWS específica.

☠️ La Trampa (Exam Hint):

> Las AMIs son Regionales.  
> Si creaste una AMI en us-east-1, NO la puedes ver en eu-west-1 a menos que hagas un AMI Copy primero.

---
🔗 **Fuentes**
- [Amazon Machine Images in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html)
- [Copy an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html)
- [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html)
