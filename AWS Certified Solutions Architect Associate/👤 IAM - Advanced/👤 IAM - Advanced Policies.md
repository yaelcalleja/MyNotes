> 💡 Concepto: Una configuración adicional para tus políticas IAM con la finalidad de dar seguridad contextual.

- 🌍 **Alcance (Scope)**
	- [x] 🌐 Global (Regional)
	- [ ] 🔒 AZ Locked (Atrapado en la Zona)
- 🔑 **Keywords (Gatillos)**
	- [ ] **Optional block -** Si en las policies tradicionales dábamos acceso a ciertos usuarios hacia nuestros servicios en la nube, estas instrucciones son más bien un bloque opcional de esas mismas políticas que añaden una condicional a dicho acceso.
	- [ ] **Only from this place -** Una de las conditions que podemos colocar a nuestras policies es que se tenga acceso a las API calls que se haga desde una IP concreta y únicamente desde ahí. A esta condición se le llama aws:**SourceIP**
	- [ ] **Only from this region -** Al igual que con awa:sourceIP,aws: **RequestedRegion** nos permite limitar las API calls a una sola región y únicamente a esa región.
	- [ ] **Only this resource from this department -** Siguiendo la línea de las posibles conditions tenemos la ec2:**ResourceTag,** esta nos permite limitar el inicio/terminado de instancias con las condiciones de solo hacerlo en ciertos recursos específicos y desde departamentos especificados. (ej: Que solo el equipo de Data pueda terminar las instancias con la tag “DataAnalytics”).
	- [ ] **You think twice -** Para esta condition (aws:**MultiFactorAuthPresent**) estamos obligando que cualquiera que quiera realizar una acción específica necesite autenticarse con MFA.
	- [ ] **Bucket policy -** Y para los bucket usamos políticas que se aplican a su arn y le damos permisos de: PutObject, GetObject, DeleteObject.
	- [ ] **The excluded club -** Otra policy dentro de aws que nos sirve es la aws:**PrincipalOrgID,** esta nos permite restringir/permitir el acceso a recursos hacia cierto grupo de AWS Organization.

☠️ La Trampa (Exam Hint):

- **Roles vs policies -** Ahora que conocemos estas capacidades de añadir políticas especializadas a nuestros recursos, le pregunta es, cuando usar un IAM role y cuando las policies, y la respuesta está en lo que quieras lograr, cuando le asociamos un role a un cliente le damos todos los permisos que ese rol permite y cuando solo le colocamos unas policies al recurso se limita a lo que la policy dicta (más los permisos que ya tenía tu cuenta por defecto; tus policies + resourse-based policy = permisos totales) y nada más, sin embargo, no todos los servicios tienen esa capacidad de añadir policies especializadas. Clave cross-account: al **asumir un role renuncias a tus permisos originales**; con una resource-based policy los conservas.
- Si el escenario necesita **usar recursos de las dos cuentas al mismo tiempo**, la respuesta es una **resource-based policy**. Si solo necesita operar **dentro** de la otra cuenta, sirve asumir un rol.

- **Trust policy**: **quién** puede asumir el rol (el principal). Es la puerta.
- **Permission policy**: **qué** puede hacer quien ya lo asumió

---
🔗 **Fuentes**
- [Cross account resource access in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_compare-resource-policies.html)
