> 💡 Concepto: Tienes 4 sabores de discos. Los rápidos (SSD) y los baratos/grandes (HDD).

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**

|   |   |   |   |
|---|---|---|---|
|**Tipo**|**Categoría**|**Uso Ideal (Keyword)**|**¿Bootable?**|
|**gp2 / gp3**|SSD (General)|Balanceado. Apps normales. **gp3** es mejor (más barato y configuras IOPS por separado).|✅ Sí|
|**io1 / io2**|SSD (Rápido)|**Mission Critical**. Bases de datos intensas. Soporta **Multi-Attach**.|✅ Sí|
|**st1**|HDD (Rápido)|**Big Data**, Data Warehousing, Log Processing. (Secuencial).|❌ No|
|**sc1**|HDD (Frío)|**Archive**. Datos que casi no tocas. El más barato de todos.|❌ No|

☠️ La Trampa (Exam Hint):

Solo los **SSD** (gp2/3 y io1/2) pueden ser **Boot Volumes** (donde instalas el OS).  
Los **HDD** (st1 y sc1) son **SOLO para DATA**. Nunca puedes arrancar Windows/Linux desde un HDD en AWS