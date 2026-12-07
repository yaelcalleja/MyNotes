- **¿Qué es?** Es un "fierro" criptográfico dedicado (Hardware físico) que AWS conecta directamente dentro de tu **VPC**.
    
- **El diferenciador clave:** Cumple con la estricta certificación **FIPS 140-3 Nivel 3** (el `hsm2m.medium` actual; el viejo `hsm1.medium` era FIPS 140-2 Nivel 3). Ojo: KMS hoy también usa HSMs FIPS 140-3 Nivel 3, así que lo que de verdad lo distingue es que es **single-tenant** y las llaves son solo tuyas.
    
- **Single-Tenant:** El hardware es 100% tuyo. No compartes recursos con otros clientes (a diferencia de KMS, que es _multi-tenant_).
    
- **Cero acceso de AWS:** Tú controlas las llaves. **AWS no tiene acceso ni visibilidad** sobre el material criptográfico. Si pierdes tus credenciales internas, AWS no puede recuperarlas.
    

### 🛡️ IAM vs. Credenciales Criptográficas (Trampa de Examen)

- **IAM (Control Plane):** Solo sirve para administrar el clúster o la instancia (aprovisionar, borrar, hacer backups del appliance).
    
- **Usuarios Internos (Data Plane):** Para generar, rotar o usar las llaves, necesitas un usuario interno del HSM (_Crypto Officer_ o _Crypto User_).
    
- **Integración:** Las aplicaciones se comunican con el HSM usando APIs estándar de la industria como **PKCS#11, Java JCE o Microsoft CNG**, _no_ con la API tradicional de AWS.
- **KMS + CloudHSM (Custom Key Store):** Si quieres la integración de KMS con todos los servicios **pero** que las llaves vivan en tu clúster de CloudHSM, creas un **CloudHSM key store** en KMS. Ojo: solo llaves simétricas AES, sin rotación automática ni Multi-Region keys.
    

### 🌍 Arquitectura y Disponibilidad

- **Multi-AZ, pero Single Region:** Despliegas el clúster de CloudHSM a través de múltiples Zonas de Disponibilidad (AZs) dentro de una **misma región** para alta disponibilidad. Si quieres multirregión, te toca levantar y sincronizar clústeres separados.
    
- **Costos:** Agárrate la cartera. **NO hay capa gratuita (Free Tier)**. Se cobra por hora desde el momento en que se aprovisiona el hardware.

---
🔗 **Fuentes**
- [What is AWS CloudHSM?](https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html)
- [Compliance validation for AWS CloudHSM](https://docs.aws.amazon.com/cloudhsm/latest/userguide/fips-validation.html)
- [AWS CloudHSM FAQs](https://aws.amazon.com/cloudhsm/faqs/)
- [AWS Key Management Service (overview)](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- [AWS CloudHSM key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html)
