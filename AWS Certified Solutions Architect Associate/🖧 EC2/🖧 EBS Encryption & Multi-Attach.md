> 💡 Concepto: Extras de los EBS volumes

🔐 **Encriptación:**

- Tiene impacto **mínimo** en latencia (casi nulo).
- **Truco:** Para encriptar un disco que _ya existe_ sin encriptar -> Snapshot -> Copy Snapshot (encrypt) -> Create Volume from Snapshot.

🔗 **Multi-Attach:**

- Solo funciona con **io1 / io2** (Family Provisioned IOPS; también el nuevo io2a).
- Permite conectar 1 disco a múltiples instancias en la **misma AZ** (Cluster-aware apps).

---
🔗 **Fuentes**
- [Requirements for Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html)
- [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html)
- [Attach an EBS volume to multiple EC2 instances using Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html)
