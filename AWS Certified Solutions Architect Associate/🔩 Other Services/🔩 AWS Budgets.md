---
tags:
  - aws
  - cost-optimization
aliases:
  - Budgets
tipo: nota
estado: en-revision
creada: 2026-12-07
---
- **¿Qué es?** Tu alarma de presupuesto. Le pones un límite de gasto (o de uso) y te avisa cuando lo pasas.
    
- **Tipos de budget:** Cost (dinero), Usage (horas, GB, etc.), y de **Reserved Instances** y **Savings Plans** (utilization y coverage: ¿estás aprovechando lo que compraste?).
    
- **Alertas:** Por **email**, por **SNS** o por ambos.
    
- **🔥 Clave de Examen - Budget Actions:** No solo avisa, también puede **actuar** (automático o con tu aprobación): aplicar una **IAM policy** o una **SCP** para frenar que se creen más recursos, o **detener instancias EC2 / RDS** específicas de tu cuenta.
    
- **🔥 Clave de Examen - Budgets vs Cost Anomaly Detection:** Budgets = umbral fijo que tú defines ("avísame si paso de $1,000"). Anomaly Detection = ML que detecta gastos raros sin que pongas umbral. Ver [[🔩 AWS Cost Anomaly Detection]].

---
🔗 **Fuentes**
- [Managing your costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [Configuring budget actions](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html)
