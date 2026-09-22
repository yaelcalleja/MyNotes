- 🏎️ **Performance Mode (Latencia/IOPS)**
	- [ ] **General Purpose (Default):** Para web servers, CMS. Baja latencia.
	- [ ] **Max I/O:** Para Big Data, paralelizaciòn masiva. (Soporta miles de clientes, pero con un poquito más de latencia).
- 🌊 **Throughput Mode (Velocidad de red)**
	- [ ] **Bursting (Default):** La velocidad depende del tamaño del disco (Más gigas = Más rápido).
	- [ ] **Provisioned:** Pagas por velocidad fija (independiente del tamaño).
	- [ ] **Elastic:** Escala automático (cobra por uso). Ideal si tu tráfico es impredecible.

☠️ La Trampa (Exam Hint):

Diferencia entre **Performance Mode** (¿Cuántos archivos toco?) vs **Throughput Mode** (¿Qué tan rápido van los datos?).