> 💡 Concepto: El guia que ayuda a tus paquetes a llegar mas rápido a su destino.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**

- [ ] **Unicast IP -** La tradicional, un servidor tiene una dirección IP y en caso de haber un segundo, ese también tiene una dirección IP distinta al anterior y para enviar información a ellos, necesitamos conocer sus direcciones IP.
- [ ] **Anycast IP -** La forma con la que Global Accelerator trabaja**,** todos los servidores comparten la misma dirección IP, pero el cliente es enrutado al servidor mas próximo a su ubicación.
- [ ] **2 Static Anycast IPs -** Para tu aplicación se te concederán 2 Anycast IP’s que enrutan a la edge location mas próxima y las edge locations reenvían el trafico por las redes privadas de AWS.
- [ ] **Targets -** Elastic IP, EC2 instances, ALB, NLB.

☠️ La Trampa (Exam Hint):

- Las diferencias de CloudFront es que Accelerator buscara acercar tu trafico a las edge locations, pero sin buscar almacenar dicha data en la cache, se usa sobre todo para trafico TCP/UDP y que es optimo para casos donde necesites una direccion IP fija.
- **Disaster Recovery** - Realiza health checks constantes. Si una región falla, redirige el tráfico a otra región sana en segundos, sin depender de los tiempos de actualización del caché DNS.

---
🔗 **Fuentes**
- [How AWS Global Accelerator works](https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-how-it-works.html)
- [Endpoints for standard accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html)
