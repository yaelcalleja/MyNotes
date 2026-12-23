# Sondeo SAA-C03 (Fase 1) - registro de progreso

Proposito: registro del sondeo de AWS Solutions Architect Associate (SAA-C03) hecho con Claude a partir de las notas de `AWS Certified Solutions Architect Associate/`. Claude lo consulta en vez de cargar todo el historial de preguntas.

## Objetivo (fijado 2026-12-07)
- Examen: SAA-C03, segunda quincena de enero 2027.
- Tiempo: ~2 h diarias (~80 h totales).
- Meta: aprobar con margen y entenderlo para el trabajo.
- Examen de practica de Stephane Maarek en curso; puntaje pendiente de compartir.

## Reglas del sondeo (de las instrucciones del proyecto)
- Una pregunta a la vez, 4 opciones + "No lo se". Opciones parejas en longitud y tono (error mio en P35: la correcta era mas larga; se repitio).
- Acierto -> subir mucho la dificultad. Fallo -> bajar y preguntar alrededor.
- Por cada parte: al menos una acertada y una fallada.
- Orden por peso del examen: Seguridad 30%, Resiliencia 26%, Rendimiento 24%, Costos 20%.

## Patrones transversales detectados
1. Sabe la mecanica de las piezas, pero no siempre conecta la palabra clave del enunciado con el servicio (cifrado, ASG health checks, fan-out).
2. Cuando duda entre dos opciones desempata buscando la palabra que confirma, no la que elimina. Trabajar tecnica de descarte.
3. Capas que "recortan" en lugar de "sumar" (SCP, permissions boundary) estan olvidadas.
4. (evaluador 2026-12-21) Idea equivocada persistente: asocia rol / resource-based policy con "manejar contraseñas". Aparece en re-sondeo P18, simulación P4 y evaluación del 2026-12-21, después de marcarse cerrada en la tutoría del 2026-12-16. Relacionado: confunde "llave" KMS con credencial o archivo local.
5. (evaluador 2026-12-22) Reconoce en opción múltiple lo que no recupera en respuesta abierta: los 4 objetivos IAM cerrados en simulaciones fallaron en escenario abierto 5-6 días después. Cuando transfiere, copia la forma del ejemplo enseñado (operador BoolIfExists) en lugar del principio.

## Diagnostico por carpeta

| Carpeta | Firme | Laguna | Prioridad |
|---|---|---|---|
| IAM - Advanced | Allow se suman entre policies/grupos (P5) | SCP no concede permisos; SCP no afecta management account; permiso efectivo = interseccion; permissions boundary; nombres Deny implicito vs explicito (P1,2,3,4,6) | ALTA |
| Security & encryption / S3 Security | Mecanica SSE-C (P9); compartir AMI cifrada con CMK (P10) | Requisito -> servicio: "controlar llave + auditar" = SSE-KMS (P8); throttling KMS = S3 Bucket Keys (P7) | MEDIA-ALTA |
| VPC | Gateway Endpoint (P11); NACL stateless + puertos efimeros (P13); TGW vs peering (P14) | Hibrido: on-prem via DX/VPN necesita Interface Endpoint, no Gateway; "no edge to edge" (P12) | MEDIA |
| ELB & ASG | Default de health check del ASG = EC2 status checks (P16) | Diagnosticar por sintoma: activar ELB health checks en el ASG (P15) | MEDIA |
| Databases / DR | Multi-AZ vs Read Replicas (P17) | Estrategias DR (Pilot Light etc.) (P19); RPO ~1s/RTO <1min cross-region = Aurora Global (dudo B/C en P18) | ALTA |
| Decoupling | Kinesis Data Streams: orden, replay, varios consumers (P21) | Fan-out SNS+SQS con filter policy (P22); visibility timeout vs duplicados (dudo en P20) | MEDIA-ALTA |
| S3 / S3 Advanced | Storage classes + lifecycle (P23); Object Lock Compliance (P24); Batch Replication (P25); EventBridge vs Event Notifications (P26) | Borde: Object Ownership "Bucket owner enforced" cross-account (P27, por descarte) | BAJA |
| EC2 | Purchasing options (P28); cluster placement group + EFA (P29) | EBS Multi-Attach: solo io1/io2, misma AZ, FS cluster-aware (P30) | MEDIA |
| Storage Extras | FSx for Windows (P31); Snowball + DataSync (P32) | Borde: Storage Gateway modos (stored vs cached) y vocabulario iSCSI/NFS/SMB (P33 por descarte) | MEDIA |
| CloudFront & Global Accelerator | OAC + bucket privado (P35) | CloudFront vs Global Accelerator (acerto dudando P34); signed URLs vs signed cookies (P36) | MEDIA-ALTA |
| Route 53 | Failover routing (P37) | Alias vs CNAME en zone apex (P38); falta probar geolocation/geoproximity/weighted | MEDIA |
| Elastic Beanstalk | Para que sirve (P38-B) | Politicas de despliegue: Immutable vs Rolling with additional batch vs blue/green (P38-C) | MEDIA |
| Serverless | Limite de tiempo de Lambda (P40); DAX (P41) | RDS Proxy con Lambda (P39); falta probar API Gateway / Step Functions | MEDIA |
| Containers | Fargate vs EC2 launch type (P42); Task Role por servicio (P43) | Task Role vs Task Execution Role (P44) | MEDIA |
| Monitoring & audit | CloudTrail = quien (P45); Config + remediacion SSM (P46); CloudWatch Agent para RAM (P47) | CloudTrail log file integrity validation (digest files con hash SHA-256 firmados) (P48) | MEDIA |
| Data & Analytics | Athena = SQL ad-hoc serverless sobre S3 (P49) | Lake Formation permisos columna/fila (P50); Redshift = BI constante con joins (P51); OpenSearch = busqueda texto completo (P52, intuyo C pero no seguro). Base del mapa servicio-caso de uso no anclada | ALTA |
| Machine Learning | Textract = texto/tablas/formularios de escaneos (P53) | Comprehend = NLP/sentimiento (P54, P55); Kendra = buscador de documentos internos; confunde Comprehend con Kendra. Mapa servicio-caso de uso poco anclado | MEDIA (pocas preguntas en examen, se arregla con tabla) |
| Other Services | Budgets = alertas de gasto (P56, con duda); SSM Session Manager sin puerto 22 (P57) | iam:PassRole con CloudFormation (P59); StackSets multi-cuenta/region (P58, por pistas del enunciado); Budgets vs Cost Explorer (mirar vs avisar) | MEDIA |
| WhitePapers | 6 pilares de Well-Architected (P61) | Trusted Advisor (revision automatica) vs Well-Architected Tool (cuestionario) (P60) | BAJA-MEDIA |
| Solution Architectures | WAF en CloudFront para bloquear IP (P62); CloudTrail + EventBridge + SNS (P63); sesiones en ElastiCache/DynamoDB (P64) | Lazy loading vs write-through (P65) | MEDIA |

## Estado
- Fase 1 (sondeo) TERMINADA el 2026-12-10: 65 preguntas, 22 carpetas.
- Fase 2 (plan): mapa de dependencias aceptado el 2026-12-10. Cajas base: Deny default, Stateful/stateless, Sync/async, RPO/RTO, Bloque/objeto/archivo. Bloques: Capas IAM, Red hibrida, Desacoplar, DR, Mapa de servicios, KMS y duenos, Estado y cache. Arriba: tecnica de descarte -> meta.
- Fase 3 con NUEVA DINAMICA (pedida por el usuario 2026-12-10): el usuario lee sus notas, explica con sus palabras, Claude refuerza huecos; al cerrar cada seccion, simulacion estilo SAA-C03 mas dificil (5 preguntas, una de respuesta multiple, opciones de longitud pareja).
- No usar dumps de preguntas reales (violan el acuerdo de certificacion). Fuentes legitimas: Official Practice Question Set gratis en Skill Builder (20 preguntas, hay version en espanol LatAm), Official Practice Exam (pago), Stephane Maarek, Tutorials Dojo.

## Fase 3 - progreso por seccion
### Seccion 1: Capas IAM (2026-12-11) - CERRADA
- Huecos corregidos en la explicacion: SCP no agrega denies (es filtro, default FullAWSAccess); boundary es de IAM, no de Organizations, aplica a usuarios y roles; ninguno concede permisos; entre capas es INTERSECCION (sumaba); management account != root de cuenta miembro (las SCP si limitan al root de cuentas miembro).
- Regla que quedo: 1) en que cuenta estoy (management -> quitar columna SCP); 2) tabla de interseccion: la identidad abre, los techos solo cierran, Deny explicito mata todo.
- Simulacion: 3/5 (estilo examen, multiple todo-o-nada). Bien: SCP + aws:RequestedRegion; CreateRole con boundary obligatorio; aws:PrincipalOrgID. Mal: cross-account copiar A->B (eligio asumir rol; correcto bucket policy, porque al asumir rol se pierden los permisos propios); multiple AccessDenied con AdministratorAccess (eligio "al grupo le falta policy"; correcto SCP + boundary).
- Pendiente de reforzar: rol asumido vs resource-based policy cross-account (se cruza con Seccion KMS y duenos).

## Verificaciones Fase 2 (2026-12-10)
- SAA-C03 sigue vigente; 4 dominios: Seguridad 30%, Resiliencia 26%, Rendimiento 24%, Costos 20%. Fuente: guia oficial docs.aws.amazon.com/aws-certification (solutions-architect-associate-03).
- Lambda: Event Functions on-demand hasta 30 min desde 2026-11-19 (antes 15). El examen probablemente siga con 15 min.
- Snowball Edge: ya no disponible para clientes nuevos desde 2025-11-07; consola Snow inaccesible tras 2026-12-31. Alternativas: DataSync (online), AWS Data Transfer Terminal (fisico). En bancos de preguntas viejos Snowball seguira apareciendo como respuesta a "muchos TB + poco ancho de banda".
- SQS: limite de mensaje 1 MiB desde 2025-08-04 (antes 256 KiB). La nota "1024 kb" es correcta.

### Re-sondeo IAM (2026-12-16) - 18 preguntas, carpeta completa
| Subparte | Firme | Laguna |
|---|---|---|
| Roles y trust policies | Rol en EC2 en vez de access keys (P4); trust policy con ec2.amazonaws.com (P2) | AssumeRole cross-account necesita DOS lados: identity policy en B + trust policy en A (P1); cadena de credenciales del SDK, el archivo ~/.aws/credentials gana al rol (P3) |
| Cross-account: rol vs resource-based | - | IDEA EQUIVOCADA (P18 y simulacion P4): cree que resource-based policy "maneja contrasenas" y que asumir rol temporal deja conservar permisos propios. Correcto: resource-based nombra el ARN del principal, sin credenciales; al asumir rol se PIERDEN los permisos propios |
| Directory Services | Managed Microsoft AD = AD real, trusts, unir EC2 (P6) | "No guardar credenciales en la nube" -> AD Connector (P5) |
| IAM Identity Center | Caso de uso SSO multi-cuenta (P7, por descarte) | Permission set = rol IAM (AWSReservedSSO_*) en cada cuenta, se asume por debajo (P8) |
| Control Tower | - | Laguna completa: landing zone, Account Factory, controls preventive (SCP) / detective (Config) / proactive (CFN hooks) (P9, P10 por contexto) |
| Conditions | Allow + condicion directa; condicion no cumplida no crea Deny (P13) | Deny + condicion negativa (doble negacion): Deny si MFA false (P11); NotIpAddress (P12) |
| Auditoria | Access Advisor = servicios usados (P14) | IAM Access Analyzer = recursos expuestos fuera de la zona de confianza (P15). Nota nueva creada |
| Organizations | Consolidated billing suma uso para tramos de volumen (P17) | RI/Savings Plans se comparten entre cuentas, no se convierten (P16) |

- Nota creada 2026-12-16: `👤 IAM - Advanced/👤 IAM Access Analyzer.md` + enlace en el MOC. Pendiente del usuario: correr vault-check y commit (sin terminal remota en esa sesion).

### Tutoria IAM (2026-12-16) - CERRADA
- Cerrado: rol asumido (pierdes tus permisos) vs resource-based (conservas los tuyos + acceso al recurso); comprobado con copia datos-b -> reportes-a.
- Cerrado: Control Tower = landing zone (OU Security con Log Archive y Audit, Identity Center, controles obligatorios) + Account Factory; OU = carpeta del arbol de Organizations, las SCP se heredan hacia abajo (incluye sub-OUs).
- Cerrado: BoolIfExists (si la llave no existe, la condicion cuenta como cumplida y el Deny aplica).
- Notas tocadas: MOC seccion "IAM Policies Structure" (Version corregida, Principal precisado, policy JSONC comentada, seccion Fuentes al final). Pendiente usuario: vault-check + commit.
- Simulacion IAM ronda 2: 4/5. Bien: Account Factory; Identity Center + AD Connector; rol cross-account para EC2 (EC2 no soporta resource-based policies); consolidated billing (RI compartidas + tramos). Mal: forzar HTTPS en bucket (eligio Allow con SecureTransport true; correcto Deny con SecureTransport false). Patron persistente: para OBLIGAR algo se usa Deny + condicion negativa, no Allow + condicion positiva.
- Siguiente: Seccion 2 KMS y duenos.


### Re-sondeo DR (2026-12-17) - PAUSADO (2026-12-22, se prioriza reenseñar IAM tras evaluación fallida)
Objetivo: `dr-estrategias-rpo-rto`. El sondeo original solo tocó DR en P17-P19, así que se hace uno corto para calibrar: RPO/RTO base, las 4 estrategias y requisito -> servicio.

| # | Subparte | Resultado | Nota |
|---|---|---|---|
| D1 | RPO vs RTO en requisito de negocio | Acierto | Snapshot nocturno incumple RPO 15 min; distingue datos vs tiempo |
| D2 | Elegir estrategia por costo mínimo + RTO holgado | Acierto con duda | Eligió Pilot Light, pero dice no recordar bien Warm Standby ni Multi-Site |
| D3 | Warm Standby vs Pilot Light (atender de inmediato) | No cuenta | Respondió B (correcta) copiando la sugerencia del placeholder de Claude Code (ya desactivada); se repregunta en abierto |

Verificación previa (docs AWS, 2026-12-17):
- El whitepaper de DR no da cifras de RPO/RTO por estrategia; solo dice "near zero" o "greater than zero". Pilot light: los servidores de app están "switched off" y no atiende sin una acción previa. Warm standby: copia "fully functional" a escala reducida que atiende tráfico de inmediato.
- Aurora Global: replicación "typically under a second", RPO de failover "typically measured in seconds", RTO "in the order of minutes" (whitepaper: promoción < 1 min). Switchover planeado: RPO 0. La regla de examen "RPO 1 s / RTO < 1 min" es una aproximación.
- DRS (Elastic Disaster Recovery): AWS lo clasifica como pilot light; la doc no publica cifras de RPO/RTO.
- DynamoDB global tables: multi-activo, last-writer-wins, RPO "low or zero".

## Bitácora
### 2026-12-16 - migración al harness
- Archivo movido de la raíz del vault a `sondeo/aws-saa-c03/sondeo.md`. Las lagunas del diagnóstico pasaron a objetivos en `estado.json`.
- Objetivos de la Sección 1 (Capas IAM) y de la tutoría IAM del 2026-12-16 quedan en caja 1 con evaluación el 2026-12-18. El resto en caja 0 (laguna, sin enseñar).

### 2026-12-21 - evaluación `iam-capas-interseccion` (evaluador)
- Resultado: fallado, SOLO preestructural. Caja 1, próxima evaluación 2026-12-23.
- Escenario: rol con AdministratorAccess en cuenta miembro; `sqs:SendMessage` cortado por el permissions boundary (no incluye sqs) y `kms:ScheduleKeyDeletion` cortado por un Deny explícito en la SCP de la OU; propuesta de añadir Allow en el rol y en la OU; misma acción KMS desde la management account.
- Evidencia: atribuyó los dos fallos a "la llave ubicada dentro del repositorio... será la primera que lee AWS" y propuso "retirar esa llave del directorio". No nombró boundary, SCP ni intersección; no distinguió Deny implícito de explícito; no aplicó la excepción de la management account (respondió que también fallaría).
- Contraste: la Sección 1 (2026-12-11) se marcó CERRADA con la regla "identidad abre, techos cierran, Deny explícito mata todo" y "en qué cuenta estoy". Cinco días después la regla no aparece en un caso con la config a la vista. No hay contrato de lección (`leccion: null`), así que el contraste es contra `sondeo.md`.
- Posible patrón (pendiente de repetirse para pasarlo a transversales): lee "llave" de KMS como credencial o archivo local que AWS "lee primero"; se parece a la cadena de credenciales del SDK (re-sondeo P3).

### 2026-12-21 - evaluación `iam-rol-vs-resource-based` (evaluador)
- Resultado: fallado, SOLO uniestructural. Caja 1, próxima evaluación 2026-12-23.
- Escenario: Lambda en Siniestros (A) mueve fotos a un bucket de Peritaje (B) y borra el original en A; B exige "solo depositar"; propuesta de asumir rol en B.
- Evidencia a favor: "al usar un role, el usuario pierde sus permisos para asumir los del role" (mecanismo correcto) y elige bucket policy en B.
- Evidencia en contra: pone "un permissions boundary que delimite a A" en el diseño de B (un boundary se adjunta a una identidad de su propia cuenta; lo que limita a "solo depositar" es la acción que concede la bucket policy). Descarta el rol porque "nos haría manejar contraseñas innecesarias", que es la idea equivocada del sondeo y contradice su propio punto 1. No nombra el ARN del rol de ejecución de la Lambda como principal ni menciona que ese rol también necesita el Allow en su identity policy en A.
- Contraste: la tutoría del 2026-12-16 dio por cerrado "rol asumido vs resource-based". El mecanismo de perder permisos sí se sostuvo; la creencia de "contraseñas" no desapareció. Sin archivo de lección (`leccion: null`).

### 2026-12-22 - evaluación `iam-deny-condicion-negativa` (evaluador)
- Resultado: fallado, SOLO multiestructural. Caja 1, próxima evaluación 2026-12-24.
- Escenario: bucket `nomina-recibos` que solo debe aceptar operaciones por `vpce-0a1b2c`, incluidos admins con AdministratorAccess; revisar un Allow + `StringEquals aws:SourceVpce`, escribir el statement correcto y predecir qué pasa con una petición sin la llave.
- Evidencia a favor: "no hay un deny explícito... una cuenta que ya tiene ciertos permisos (como la de administrador) puede hacer cualquier movimiento incluso sin pertenecer a la VPC". Justifica bien por qué el Allow no obliga.
- Evidencia en contra: el statement usa `Deny` con `BoolIfExists` sobre `aws:SourceVpce` con valor `vpce-0a1b2c`: operador booleano sobre una llave de texto y sin negación (no deniega "lo que no es" el endpoint). En el punto 3 cree que, si la llave no viene, la condición "ni siquiera es evaluada" y no aplica; con operador negativo o `...IfExists`, la llave ausente hace que la condición se cumpla y el Deny aplique.
- Contraste: la tutoría del 2026-12-16 cerró `BoolIfExists` y la simulación corrigió "Deny con SecureTransport false". Se transfirió la mitad (usar Deny) y la forma del operador del caso enseñado, pero no el principio de la condición negativa ni el comportamiento con llave ausente.
- Posible patrón: copia el operador del ejemplo de la lección a un caso con otro tipo de llave.

### 2026-12-22 - evaluación `iam-control-tower-identity-center` (evaluador)
- Resultado: fallado, SOLO uniestructural. Caja 1, próxima evaluación 2026-12-24.
- Escenario: cadena de ópticas, 20 cuentas que nacen con las mismas reglas y registro central; login con el AD de oficinas centrales sin copia del directorio ni contraseñas en la nube; grupo `DBA-Norte` con admin solo en 3 cuentas.
- Evidencia: "usamos control tower, ahí aplicamos nuestras reglas para que cada cuenta se genere con esa configuracion". No recuerda los nombres (Account Factory; "algo de pool") ni la parte de identidad: no aparecen Identity Center, AD Connector ni permission sets. Pidió darla por fallida.
- Contraste: la tutoría del 2026-12-16 marcó cerrado Control Tower (landing zone + Account Factory) y la simulación ronda 2 acertó Account Factory e Identity Center + AD Connector en formato de opciones. En respuesta abierta, seis días después, solo queda Control Tower como "estandarizar cuentas". El acierto en opción múltiple fue reconocimiento, no recuerdo.

### 2026-12-22 - cierre de la tanda (evaluador)
- 4 evaluados, 0 aprobados. Todos los objetivos IAM de caja 1 regresan a caja 1 (próximas: capas y rol el 2026-12-23; deny y Control Tower el 2026-12-24).
- Señal general: lo que la Fase 3 marcó como CERRADO se apoyaba en simulaciones de opción múltiple. En respuesta abierta no se sostiene. Recomendación al profesor: comprobar cada caja con escenario abierto antes de cerrarla.
