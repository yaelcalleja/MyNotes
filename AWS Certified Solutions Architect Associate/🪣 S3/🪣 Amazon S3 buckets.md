> 💡 Concepto: Son espacios de memoria donde se alojan tus cosas en la nube, eso quiere decir que si subes algo a AWS, ese algo se guarda en buckets en forma de “objetos”.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Namespace Global
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Standard static website container** - Se usan mucho para las paginas web estáticas
	- [ ] **Policies dependent** - Cuando queremos permitir el trafico a nuestro bucket, necesitamos policies que lo protejan.
	- [ ] **Asynchronous replicas** - Se puede copiar un contenido de un contenedor a otro de forma a-sincrónica, de manera que el otro contenedor recibirá los objetos del primero.
	- [ ] **Versioning -** Se tiene que activar al nivel del bucket y nos permite actualizar archivos dentro del bucket y al mismo tiempo mantener la version anterior de ese mismo archivo.
	- [ ] **Unique names** - Cada bucket debe tener un nombre único a lo largo de todo el mundo.
	- [ ] **Buckets capacity** - Infinita. Tamaño máximo por objeto : **5 TB.**

☠️ La Trampa (Exam Hint):

- **Extras de las Asynchronous Replicas:**
    
	Para usarlos debe activarse en versionado en ambos buckets y no esta permitido el chained replicas, solo se puede copiar de de bucket 1 a bucket 2, bucket 2 no puede copiar a un 3er bucket.
    
	- **CRR**: Cross Region Replicas
	- **SRR**: Same Region Replicas