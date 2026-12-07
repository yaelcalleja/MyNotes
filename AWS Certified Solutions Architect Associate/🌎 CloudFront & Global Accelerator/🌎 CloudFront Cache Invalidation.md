> 💡 Concepto: La capacidad de retirar cierto contenido de la cache de CloudFront antes de que expire el .

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Multi Selector -** Se puede invalidar todos los archivos usando * o cierto path con /path/*.
	- [ ] **Updates Refresher -** Si algo dentro del origen de tu backend se actualiza, CloudFront ni se inmutara hasta que el TTL (Time To Live) expire, por ello nos permite refrescar la cache brincando TTL.

☠️ La Trampa (Exam Hint):

Se retira el contenido del cache y despues CloudFront vuelve a hacer la peticion del contenido a tu origen, pero ahora con el contenido actualizado.

---
🔗 **Fuentes**
- [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html)
- [Pay for file invalidation](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PayingForInvalidation.html)
