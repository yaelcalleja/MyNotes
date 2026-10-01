> 💡 Concepto: Los logs de la interacción con tus buckets de S3.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Movements recorder -** Cualquier movimiento sea o no autorizado, ses guarda en los logs.
	- [ ] **Audit tool -** Sirve para auditar cualquier movimiento sospechoso dentro de tus buckets.
	- [ ] **Analysis tool -** Se integran nativamente con Amazon Athena para analizar los logs usando consultas SQL (SELECT * FROM logs WHERE status=403).

☠️ La Trampa (Exam Hint):

- NO usar el bucket de los logs que quieres guardar, para guardar el archivo de los logs, eso es un loop infinito porque cada cambio dentro del bucket dispara un record, ese record se guarda en el archivo y después invoca al log de regreso porque se volvió a cambiar el mismo bucket, entonces se vuelve infinito y llenara el espacio dentro de tu bucket.
- Los S3 Access Logs funcionan bajo el modelo de "Best Effort" (Mejor Esfuerzo). Esto significa que un log puede tardar minutos o hasta un par de horas en aparecer en el bucket. Si la pregunta del examen te exige **monitoreo de API en tiempo real o auditoría estricta**, la respuesta correcta no es S3 Access Logs, es **AWS CloudTrail (Data Events)**.