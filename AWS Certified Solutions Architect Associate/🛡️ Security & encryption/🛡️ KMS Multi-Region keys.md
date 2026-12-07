> 💡 Concepto: KMS que no está limitado a una sola región, las keys viven en multiples regiones.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Multi-Region (Regional)
	- [ ] 🔒 Per region (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **One to many -** Usas una primary key que creas en una región y el resto de regiones se sincronizan con esa primary key para heredar sus atributos.
	- [ ] **Multi-Region keys -** Puedes encriptar en una región y desencriptar en otra región con una misma llave, además al habilitar la rotación de la primary key, sus hijas la tendrán activada automáticamente. Pero eso no significa que sea global, se replican en múltiples de regiones pero no está disponible de forma global.
	- [ ] **Sons but not twins -** Si bien los hijos usan los atributos y métodos de sus padres, una vez nacieron se tratan de forma individual.

☠️ La Trampa (Exam Hint):

- A grandes rasgos no es ideal usar este servicio a menos que hablemos de unos casos de uso muy específicos: global client-side encryption, encryption on Global DynamoDB, Global aurora.
- Si tenemos una DB global y queremos insertar información que no sea accesible (ni por los administradores de la cuenta) más que por las personas que tienen la llave usamos esta funcionalidad, así la encriptación se hace client side y si el cliente se mueve de locación la llave puede replicarse en esa región.

---
🔗 **Fuentes**
- [Multi-Region keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html)
