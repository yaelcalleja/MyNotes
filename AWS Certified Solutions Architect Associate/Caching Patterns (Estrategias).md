> 💡 Concepto: Las reglas de juego sobre **cuándo** guardar los datos en la memoria RAM y cuándo borrarlos.

- 🌍 **Alcance (Scope)**
	- [ ] 🌐 Global (Regional)
	- [x] ⚙️ **Application Side:** Se configura en tu código (Python/Java), no en la consola de AWS.
- 🔑 **Keywords (Gatillos)**
	- [ ] **Lazy Loading (Perezoso):** Solo guarda en caché si alguien lo pide. (Ahorra RAM, pero la primera lectura es lenta).
	- [ ] **Write-Through (Escribano):** Guarda en caché al mismo tiempo que en la DB. (Dato siempre fresco, pero escritura lenta).
	- [ ] **TTL (Time To Live):** Cronómetro de autodestrucción para evitar datos viejos.

☠️ La Trampa (Exam Hint):

Si el escenario dice: _"Los usuarios están viendo datos viejos o desactualizados (Stale Data)"_.**Solución:** Tienes un problema con tu estrategia de caché. Probablemente necesitas bajar el **TTL** o cambiar a **Write-Through**.