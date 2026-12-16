---
name: laboratorio
description: Crea, prueba, ejecuta y destruye laboratorios prácticos del harness (Arch Linux con Docker/KVM, o AWS con plan gratuito) con scripts setup/check/teardown que verifican el estado real del sistema. Úsala cuando una lección o evaluación necesite práctica real, cuando pidan "un lab", "práctica" o "ponme a romper/arreglar algo", o para revisar si el alumno resolvió un laboratorio.
---

# laboratorio

Un laboratorio convierte "creo que lo entiendo" en "el sistema dice que funciona". Cada uno vive en `labs/<tema>/<lab>/` y se verifica con un script, no con la palabra del alumno.

## Dónde corre

| Entorno | Cuándo | Límites |
|---|---|---|
| **Arch Linux** (por defecto) | Linux, systemd, redes, Docker, Compose, Ansible, Terraform local, CI con runner local | Nombres de recursos con prefijo `lab-`. Preferir nivel usuario (`systemctl --user`, directorio en `$HOME`) |
| **KVM/libvirt en Arch** | Cuando hace falta una máquina "remota" (Ansible contra otro host, hardening) | VMs con prefijo `lab-` |
| **LocalStack en Docker** | S3, SQS, SNS, Lambda, DynamoDB a nivel de API | No simula IAM real ni red de VPC |
| **AWS real** | Solo lo que no se simula: IAM entre cuentas, VPC, despliegues reales | Ver "AWS" abajo |

Nunca: el servidor Debian del trabajo, datos o nombres reales de la empresa, credenciales dentro de `labs/`.

**Si la sesión de Claude Code no corre en el Arch** (el vault vive en Windows): el alumno ejecuta los scripts en el Arch y pega la salida, o, si ya tiene SSH configurado, `ssh <host> 'bash -s' < labs/<tema>/<lab>/check.sh`. Pregunta cuál usar la primera vez y anótalo en `sondeo/README.md`.

## Estructura de un laboratorio

```
labs/<tema>/<lab>/
├── README.md     escenario, objetivo, prerrequisitos, tiempo, cómo empezar. SIN solución
├── setup.sh      deja el sistema en el estado inicial (normalmente roto)
├── check.sh      verifica el estado final; una línea PASS/FAIL por criterio; exit 0 solo si todo pasa
└── teardown.sh   deja el sistema como estaba, sin errores aunque se corra dos veces
```

Copia `labs/_plantilla/` para empezar.

### README.md
- Escenario en formato de la skill `escenario` (meta, rol, situación con restricciones; sin nombrar la solución).
- `Objetivo:` id del objetivo en `sondeo/<tema>/estado.json` si existe.
- Prerrequisitos (paquetes, grupo `docker`, etc.) y tiempo estimado (15-40 min; si es más, pártelo).
- Restricciones que `check.sh` hace cumplir ("sin root", "sin mover el servicio a nivel sistema").

### Scripts
- `#!/usr/bin/env bash` y `set -euo pipefail` (en `check.sh`, `set -uo pipefail` para que un fallo no corte el resto de comprobaciones).
- Finales de línea LF (lo asegura `.gitattributes`). Ejecutar con `bash script.sh`, no depender del bit de ejecución.
- Idempotentes: correr `setup.sh` o `teardown.sh` dos veces no rompe nada.
- Sin `sudo` escondido. Si algo requiere root, el script lo dice y se detiene; el alumno decide.
- `check.sh` comprueba **estado real** (servicio activo, puerto que responde, archivo actualizado hace menos de N s, recurso con la etiqueta correcta), no que exista una línea en un archivo. Los mensajes de FAIL describen el síntoma, no la solución.
- Todos los recursos con prefijo `lab-` o etiqueta `harness-lab=<lab>`, para que `teardown.sh` borre solo lo suyo.

## Crear un laboratorio nuevo

1. Parte del objetivo y su `evidencia`. Pregúntate: ¿qué estado del sistema solo se alcanza si el alumno entendió?
2. Prefiere **romper y arreglar**: `setup.sh` deja 2-4 fallos realistas y relacionados con el objetivo (no trampas arbitrarias).
3. Escribe `check.sh` con un criterio por fallo y uno de resultado final.
4. **Prueba antes de entregarlo**, en el Arch:
   1. `setup.sh` → `check.sh` debe dar FAIL.
   2. Aplica la solución conocida → `check.sh` debe dar PASS.
   3. `teardown.sh` → el sistema queda limpio; `teardown.sh` otra vez no falla.
   Si no puedes ejecutarlo tú, pídele al alumno que corra `setup.sh` y `check.sh` y confirma que da FAIL; no le des la solución para probar el PASS.
5. Enlaza el laboratorio desde el Contrato de la lección.

## Ejecutar con el alumno

- **Profesor (práctica):** puede usar la escalera de pistas de `ensenar-leccion`. Al terminar, pide al alumno que explique qué arregló y por qué (eso es lo que se califica después, junto con el check).
- **Evaluador:** sin pistas. Corre o pide la salida de `check.sh`. Rojo = fallado. Verde = califica además la explicación con SOLO.
- Siempre cierra con `teardown.sh`.

## AWS

La cuenta del alumno es del plan gratuito nuevo (creada después del 15-07-2025): créditos que vencen a los 6 meses de creada la cuenta o al agotarse, lo que pase primero, y algunos servicios restringidos.

Antes de cada laboratorio en AWS:
1. Pide al alumno que revise en la consola (Billing, Free Tier / Credits) cuántos créditos y días le quedan, y anótalo en la Bitácora del tema.
2. Confirma que existe un AWS Budget con alerta; si no, el primer laboratorio de AWS es crearlo.
3. Región fija (la que use el alumno) y etiqueta `harness-lab=<lab>` en todo.
4. `teardown.sh` borra por etiqueta y al final lista lo que quede con esa etiqueta; debe salir vacío.
5. Nada de NAT Gateway, instancias grandes ni recursos que cobren por hora sin necesidad; si el objetivo lo exige, que el laboratorio dure minutos y diga el costo estimado en el README.
