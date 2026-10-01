> 💡 Concepto: ELB reparte el tráfico (Hostess) y ASG ajusta la cantidad de servidores (Gerente). Juntos logran Elasticidad.

- 🚦 **Tipos de Load Balancer**
	- [ ] **ALB (Application):** Capa 7 (HTTP/S). Inteligente (Rutas, Microservicios, WAF). Lento.
	- [ ] **NLB (Network):** Capa 4 (TCP/UDP). Ultra Rápido (Millones de RPS). IP Estática.
	- [ ] **GWLB (Gateway):** Capa 3 (IP). Para Firewalls de terceros (Palo Alto, Fortinet).
- 📈 **ASG Scaling Policies**
	- [ ] **Target Tracking:** "Mantén el CPU al 40%". (El más usado/fácil).
	- [ ] **Step/Simple:** "Si CPU > 70%, agrega 2". (Reglas manuales).
	- [ ] **Scheduled:** "Prende 10 servers el viernes a las 8 PM". (Predecible).
	- [ ] **Predictive:** IA analiza historial y escala proactivamente.

☠️ La Trampa (Exam Hint):

> Cross-Zone Load Balancing:
> 
> - **ALB:** Viene activado por defecto y es GRATIS.
> - **NLB:** Viene desactivado y CUESTA dinero si lo prendes.
> 
> **ASG Cooldown:** Periodo de espera (Default 300s) después de escalar para evitar bucles infinitos de crear/borrar instancias.
> 
> **ASG Maximum:** Es ley inflexible, si el maximo de instancias es X no importa que tan cargadas esten las instancias, no se colocan mas de las maximas establecidas,