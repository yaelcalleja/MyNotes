> 💡 Concepto: Tu mejor herramienta para governance y compliance para un entorno de multi-cuentas en AWS basado en las mejores prácticas.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Organizations -** Usa organizations para crear cuentas
	- [ ] **Guardrails -** Es el secreto de este servicio, son guardias que te ayudan a controlar el estado de los usuarios IAM (hoy AWS los llama **controls**), en este caso son 3:
		- **Preventive Guardrail:** Usa SCPs (Service Control Policies) y te permite por ejemplo restringir a todas tus cuenta ciertas regiones.
		- **Detective Guardrail:** Te permite por ejemplo (usando Config) rastrear recursos sin tags.
		- **Proactive Guardrail:** Revisa los recursos _antes_ de que se creen (con CloudFormation) y bloquea los que no cumplen.
	- [ ] **Landing Zone y Account Factory -** La landing zone es tu entorno multi-cuenta bien armado; el **Account Factory** es la plantilla para crear cuentas nuevas ya con la configuración aprobada.

☠️ La Trampa (Exam Hint):

Te permite usa SNS para enviar notificaciones a un admin por ejemplo si se intenta violar alguna restricción (pero SNS puede enviar a cualquier servicio por lo que puede hasta invocar una función lambda).

---
🔗 **Fuentes**
- [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)
- [What Is AWS Control Tower?](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)
