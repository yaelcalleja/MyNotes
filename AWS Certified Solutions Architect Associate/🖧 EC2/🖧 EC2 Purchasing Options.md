> 💡 Concepto: Las diferentes formas de "pagar la renta" de tu servidor virtual.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] 🔒 AZ Locked (La instancia vive en una zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **On-Demand:** Paga por segundo/hora. Sin compromiso. Caro. Para cargas cortas o impredecibles .
	- [ ] **Reserved (Standard):** Contrato 1-3 años. ~72% descuento. Para bases de datos o cargas estables.
	- [ ] **Convertible Reserved:** Contrato 1-3 años. ~66% descuento (menos que el Standard por la flexibilidad). Puedes cambiar el tipo de instancia (ej. de T3 a M5) si tus necesidades cambian.
	- [ ] **Spot:** Capacidad sobrante (ya NO es subasta: AWS pone el precio según oferta/demanda). Para procesos que pueden fallar/interrumpirse .
	- [ ] **Savings Plans:** Te comprometes a gastar X **$/hora** durante 1 o 3 años (hasta **72%** de descuento). **Compute Savings Plans** (hasta 66%): cualquier familia y región, y también cubren **Fargate y Lambda**. **EC2 Instance Savings Plans** (hasta 72%): atado a una familia de instancia en una región.

☠️ La Trampa (Exam Hint):

**Spot Instances** son las más baratas (~90% descuento) pero te las pueden quitar en cualquier momento. **Dedicated Hosts** son para licencias de software complejas (BYOL).

---
🔗 **Fuentes**
- [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html)
- [Amazon EC2 Reserved Instances Pricing](https://aws.amazon.com/ec2/pricing/reserved-instances/)
- [Exchange Convertible Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-convertible-exchange.html)
- [Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html)
- [Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [Amazon EC2 Dedicated Hosts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html)
- [What are Savings Plans?](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html)
- [Savings Plans types](https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html)
