> 💡 Concepto: El puente que conecta a la arquitectura híbrida de la nube.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Hybrid cloud -** Poco a poco la nube se inclina sobre la infraestructura híbrida, dónde una parte de tu infraestructura está en la nube y otra parte se encuentra en tus instalaciones.
	- [ ] **Casos de uso -**
		- **Recuperación de desastres -** Respaldar tu data ubicada en el site dentro de la nube.
		- **Respaldo y restauración -** Permitiéndote realizar ambas opciones a tu data.
		- **Extender tu almacenamiento -** Para optimizar la capacidad de tu data y su manipulación.
		- **Incorporar accesos de baja latencia** de tu data en el site

☠️ La Trampa (Exam Hint):

- [ ] Los tipos son:
	- **S3 File Gateway -** Disponible solo para buckets S3 (NO glacier) y permite conectar de tu servidor en site a tu bucket dentro de la nube. Traduce tus peticiones a HTTPS comprensibles por AWS S3 bucket.
	- **Volume Gateway -** Disponible para iSCI y puede ser conectado a S3 buckets o Block storage.
	- **Tape Gateway -** Hay algunas empresas que tienen sus backups en cintas aún, ahí es donde tape gateway se adapta para funcionar con ello.