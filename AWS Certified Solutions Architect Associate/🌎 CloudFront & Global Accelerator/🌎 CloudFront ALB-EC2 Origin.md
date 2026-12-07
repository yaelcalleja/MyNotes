> 💡 Concepto: Permite transportar contenido de tus aplicaciones dentro de tu Backend

- 🌍 **Alcance (Scope)**
	- [ ] **🔒 VPC Origins**: De los usuarios a las edge locations, de ahí a tu CloudFront y de tu CloudFront a tu VPC Origin dónde está tu subneting privado de Backend.
	- [ ] 🌐 **Public Network origin**: Permite conectarse desde el internet público, necesitas una instancia EC2 publica con permiso de conectar las IP’s que provienen de tus edge locations.
- 🔑 **Keywords (Gatillos)**
	- [ ] **Not exposure needed -** En la opción de VPC Origins, no exponemos todo el tráfico de tu VPC, solo lo que queremos que CloudFront exponga.
	- [ ] **Targets -** ALB (Application Load Balancer), NLB (Network Load Balancer) y EC2 instances.

☠️ La Trampa (Exam Hint):

Actualmente lo más usado es VPC Origins, porque en el caso de internet público, si alguien cambia los security groups de tu instancia, ALB o NLB, estará más expuesto que solo el tráfico de tu CloudFront.

---
🔗 **Fuentes**
- [Restrict access with VPC origins](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html)
