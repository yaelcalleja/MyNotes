# sondeo/

Memoria del harness: lo que se sabe del alumno por tema. Los agentes la leen al empezar cada sesión en lugar de depender del historial de chat. Está fuera de git.

## Estructura

```
sondeo/
├── README.md                      este archivo
├── _plantillas/
│   ├── sondeo.md                  plantilla del diagnóstico de un tema
│   ├── estado.json                plantilla del estado de objetivos
│   └── leccion.md                 plantilla de contrato + registro
└── <tema>/                        slug en kebab-case: docker, ci-cd, aws-saa-c03...
    ├── sondeo.md                  diagnóstico legible: objetivo, patrones, firme/laguna, bitácora
    ├── estado.json                objetivos de aprendizaje y su caja de repaso
    └── lecciones/
        └── AAAA-MM-DD-<slug>.md   contrato (antes) + registro (después) de cada lección
```

## Cómo buscar sin llenar el contexto

- Estado de un tema: lee `estado.json` y la sección `Diagnóstico` de `sondeo.md`.
- Evaluaciones vencidas en todos los temas: `grep -rn '"proxima_evaluacion"' sondeo/*/estado.json` y compara con la fecha de hoy.
- Lo que se enseñó sobre algo: `grep -rln "<palabra>" sondeo/<tema>/lecciones/` y lee solo esas lecciones.
- Patrones de error del alumno: sección `Patrones transversales` de cada `sondeo.md`.

## estado.json: quién toca qué

| Campo | profesor | evaluador |
|---|---|---|
| `objetivos[]` (agregar) | sí | no |
| `id`, `descripcion`, `depende_de`, `evidencia` | sí, al crear | no |
| `ensenado`, `leccion` | sí | no |
| `proxima_evaluacion` | solo la primera vez (enseñado + 2 días) | sí |
| `caja`, `solo`, `dominado`, `ultima_evaluacion`, `historial` | no | sí |

## Cajas de repaso (Leitner)

| Caja | Significa | Siguiente evaluación |
|---|---|---|
| 0 | Laguna detectada, aún no enseñada | cuando se enseñe |
| 1 | Enseñado o fallado en la última evaluación | +2 días |
| 2 | Aprobado una vez | +7 días |
| 3 | Aprobado dos veces | +21 días |
| 4 | Aprobado tres veces | +60 días; si aprueba aquí, `dominado: true` |

Aprobar = nivel SOLO `relacional` o `abstracto` en un escenario nuevo, y `check.sh` en verde si hubo laboratorio. Fallar regresa el objetivo a la caja 1.
