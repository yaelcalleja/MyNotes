> 💡 Concepto: El auditor de tu cuenta de AWS, te da governance, compliance y auditoria para tus servicios, los eventos se registran y duran 90 días en CloudTrail.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional) — ojo: es **regional**, el Event history guarda los eventos de la región donde pasaron
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Log Auditor -** Todos los movimientos (API calls / eventos) que se hacen dentro de AWS realizados por Console, SDK, CLI y servicios de AWS, pueden ser obtenidos por medio de CloudTrail.
	- [ ] **Events -** Existen los eventos que por default son registrados (Operaciones que son realizadas en los recursos de tu cuenta AWS) y los que necesitas configurar para que los registre (Data events que solo te informan de movimientos en la data almacenada y que por la cantidad serían demasiados eventos).
	- [ ] **CloudTrail Insights -** Te permite detectar actividad sospechosa en tu cuenta, primero analiza las actividades usuales de tu sistema y después se mantiene analizando en caso de una actividad inusual

☠️ La Trampa (Exam Hint):

- **Más de 90 días -** Si te piden guardar la auditoría por años o analizarla después, el Event history no basta (solo 90 días): crea un **Trail** que mande los logs a un **S3 bucket** y los consultas con **Athena** (o los mandas a CloudWatch Logs para alarmas). El Event history no se alarga: la respuesta siempre es el Trail.
- **Todas las regiones / todas las cuentas -** "Auditar todo en todas las regiones y todas las cuentas de la Organization en un solo lugar" → **Organization trail** (multi-Region) creado desde la management account (o la delegated admin), todo cae en un solo bucket de S3. No es crear un trail a mano en cada cuenta y región.
- **Logs sin manipular -** "¿Cómo pruebo que nadie modificó o borró los logs de CloudTrail?" → activa **Log file integrity validation** (digest files con SHA-256 firmados) y lo validas con la CLI. Para blindar más el bucket: MFA Delete. Si la pregunta es "quién lo hizo vs cómo estaba antes", eso está en [[👀 AWS Config]].

---
🔗 **Fuentes**
- [Working with CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
- [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html)
- [Creating a trail for your AWS account](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail.html)
- [Validating CloudTrail log file integrity](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html)
