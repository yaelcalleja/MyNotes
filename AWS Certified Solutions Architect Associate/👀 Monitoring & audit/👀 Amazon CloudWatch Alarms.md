> 💡 Concepto: La notificación que te salva el pellejo y el de tu servidor.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Another CloudWatch Feature -** Siguiendo la conversación de CloudWatch este es fundamental porque usando las métricas ya mencionadas, podemos configurar alarmas para tus servidores.
	- [ ] **Alarm states -** Existen 3 estados posibles para las alarmas; OK, INSUFFICIENT DATA, ALARM
	- [ ] **Periods -** Son el la longitud en el tiempo con el que se medirá la métrica y las que sueles ser de mayor resolución son de 10 sec, 30 sec o múltiples de 60 sec.
	- [ ] **Alarm actions -** Una alarma puede: notificar por **SNS**, hacer **acciones de EC2** (stop, terminate, reboot, **recover**) o escalar un **Auto Scaling group**.

☠️ La Trampa (Exam Hint):

- **Composite Alarms -** Una de los usos comunes de las alarmas es crear alarmas sobre alarmas, es decir una alarma sobre otras alarmas ya existente que con OR y AND te ayuden a recibir las alarmas solo en situaciones específicas (ej; Si una alarma me dice alto consumo de CPU y alto consumo de red, no notificar, pero si me dice alto consumo de CPU y bajo consumo de red, notificar). Esto vendrá en el exámen.

---
🔗 **Fuentes**
- [Metrics concepts (periodos de alarmas de alta resolución)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html)
- [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html)
- [Alarm actions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-actions.html)
