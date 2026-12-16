# Rúbrica SOLO calibrada

Taxonomía SOLO (Biggs y Collis, 1982) aplicada a respuestas técnicas. El nivel describe la **estructura** de la respuesta (cuánto relaciona sus partes), no cuánto texto tiene.

## Niveles

| Nivel | Valor en `estado.json` | Cómo se ve en una respuesta técnica | ¿Aprueba? |
|---|---|---|---|
| Preestructural | `preestructural` | No aborda el problema, o usa una idea equivocada como base ("la resource-based policy guarda credenciales") | No |
| Uniestructural | `uniestructural` | Usa una sola pieza correcta y se queda ahí; decisión sin justificar o justificada con un solo dato | No |
| Multiestructural | `multiestructural` | Nombra varias piezas correctas pero como lista; no explica cómo interactúan ni por qué una gana sobre otra en este caso | No |
| Relacional | `relacional` | Conecta las piezas con el caso: explica el mecanismo, por qué la alternativa falla aquí y qué restricción decide | Sí |
| Abstracto extendido | `abstracto` | Además generaliza: anticipa cuándo cambiaría la decisión, la lleva a otro contexto o detecta una restricción no dicha | Sí |

Reglas de desempate:
- Ante la duda entre dos niveles, el inferior, anotando qué faltó para el superior.
- Una idea equivocada central baja a preestructural aunque el resto sea correcto.
- Decisión correcta con justificación incorrecta: como mucho uniestructural (acertó sin entender).
- Con laboratorio: `check.sh` en rojo = no aprueba, sin importar el nivel de la explicación.

## Ejemplos calibrados

### Ejemplo 1 · IAM cross-account

Escenario: "Un job en la cuenta Ventas (A) debe copiar cada noche un archivo de su bucket a un bucket de Auditoría (B). Auditoría exige que nadie de Ventas tenga acceso a nada más en B. Tu compañero propone que el job asuma un rol en B. ¿Funciona? Propón el diseño, justifícalo y di qué descartaste."

| Respuesta | Nivel | Por qué |
|---|---|---|
| "Sí, asume el rol y ya tiene permisos en B." | Uniestructural | Una pieza (asumir rol). No ve que al asumir el rol pierde los permisos de A y no puede leer el origen. |
| "Se puede con rol o con bucket policy. El rol da credenciales temporales; la bucket policy da permisos al principal. Usaría la bucket policy." | Multiestructural | Conoce las dos piezas y elige bien, pero no conecta la elección con el caso: no dice por qué el rol falla aquí. |
| "El rol no sirve: al asumirlo el job deja sus permisos de A y ya no puede leer el bucket de origen. Con una bucket policy en B que permita `s3:PutObject` solo al ARN del rol del job, el job conserva sus permisos de A y solo gana escritura en ese bucket, que cumple 'nada más en B'. Descarto el rol en B por eso." | Relacional | Mecanismo, por qué falla la alternativa en este caso y qué restricción decide. |
| Lo anterior, más: "Si Auditoría además quiere que los objetos sean suyos, agregaría Object Ownership 'bucket owner enforced'; y si el bucket de B cifra por defecto con una KMS key de B, la key policy de esa key también tendría que permitir al rol de A." | Abstracto | Anticipa restricciones no dichas y cuándo cambia el diseño. |

### Ejemplo 2 · systemd

Escenario: "Un servicio de usuario debería arrancar al iniciar sesión y no lo hace. `systemctl --user is-enabled` dice `enabled`. En el unit file está `WantedBy=multi-user.target`. ¿Por qué no arranca y qué cambias?"

| Respuesta | Nivel | Por qué |
|---|---|---|
| "Hay que hacer `enable --now`." | Preestructural | Ya está enabled; no aborda el síntoma. |
| "Cambiar a `default.target`." | Uniestructural | Correcto pero sin mecanismo; pudo ser memoria. |
| "Los targets de usuario no son los de sistema; `multi-user.target` no existe en el manager de usuario. `enable` creó el symlink en `multi-user.target.wants` y nada activa ese target, por eso dice enabled pero no arranca. Con `WantedBy=default.target`, `disable` y `enable` de nuevo, el symlink queda en el target que el manager de usuario sí alcanza." | Relacional | Explica por qué `enabled` no garantiza arranque y conecta el `[Install]` con el symlink. |

## Formato de calificación

```
Objetivo: <id>
Nivel: <nivel>   Resultado: aprobado | fallado
Evidencia: "<frase exacta de la respuesta que fija el nivel>"
Faltó para el siguiente nivel: <una línea>
```
