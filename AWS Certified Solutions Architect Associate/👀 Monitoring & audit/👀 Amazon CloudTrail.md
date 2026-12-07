> 💡 Concepto: El auditor de tu cuenta de AWS, te da governance, compliance y auditoria para tus servicios, los eventos se registran y duran 90 días en CloudTrail.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Log Auditor -** Todos los movimientos (API calls / eventos) que se hacen dentro de AWS realizados por Console, SDK, CLI y servicios de AWS, pueden ser obtenidos por medio de CloudTrail.
	- [ ] **Events -** Existen los eventos que por default son registrados (Operaciones que son realizadas en los recursos de tu cuenta AWS) y los que necesitas configurar para que los registre (Data events que solo te informan de movimientos en la data almacenada y que por la cantidad serían demasiados eventos).
	- [ ] **CloudTrail Insights -** Te permite detectar actividad sospechosa en tu cuenta, primero analiza las actividades usuales de tu sistema y después se mantiene analizando en caso de una actividad inusual

☠️ La Trampa (Exam Hint):

- **Composite Alarms -** Una de los usos comunes de las alarmas es crear alarmas sobre alarmas, es decir una alarma sobre otras alarmas ya existente que con OR y AND te ayuden a recibir las alarmas solo en situaciones específicas (ej; Si una alarma me dice alto consumo de CPU y alto consumo de red, no notificar, pero si me dice alto consumo de CPU y bajo consumo de red, notificar). Esto vendrá en el exámen.

---
🔗 **Fuentes**
- [Working with CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
- [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html)
