# .claude/skills

Skills del harness: procedimientos reutilizables que un agente carga cuando la tarea coincide con su descripción. Los agentes que las usan están en `.claude/agents/` y el diseño general en `docs/ARCHITECTURE.md`.

## Formato

Una carpeta por skill, con un `SKILL.md` dentro:

```
.claude/skills/
└── <nombre-skill>/
    ├── SKILL.md        obligatorio
    ├── scripts/ …      opcional (scripts de apoyo)
    └── evals/ …        casos de prueba: case.yaml, prompt.md, place-files.sh, files/, graders/
```

`SKILL.md`:

```markdown
---
name: nombre-skill
description: Qué hace y cuándo usarla (el agente decide con esta línea).
---

# Instrucciones
Pasos concretos, referenciando `CLAUDE.md` y `docs/ARCHITECTURE.md` cuando aplique.
```

## Skills

| Skill | Descripción |
|---|---|
| [vault-check](vault-check/SKILL.md) | Valida enlaces, MOC, notas huérfanas, nombres y tags del vault |
| [frontmatter-nota](frontmatter-nota/SKILL.md) | Normaliza el frontmatter de cada nota al formato base, con diff y aprobación |
| [verificar-nota](verificar-nota/SKILL.md) | Contrasta una nota con fuentes oficiales, corrige lo mínimo y reporta cada cambio con su fuente |
| [complementar-nota](complementar-nota/SKILL.md) | Añade lo que el examen pregunta y la nota no dice: rellena marcadores de Exam Hint, temas faltantes (máx. 5 por nota) y notas vacías o nuevas, con fuentes oficiales |
| [ensenar-leccion](ensenar-leccion/SKILL.md) | Flujo de una lección (sondeo, plan, una caja por mensaje, pistas escalonadas) adaptado a TDAH y plantilla de la nota que escribe el alumno |
| [escenario](escenario/SKILL.md) | Escenarios de transferencia (GRASPS) en lugar de preguntas de repetición, y rúbrica SOLO calibrada para calificarlos |
| [laboratorio](laboratorio/SKILL.md) | Crear, probar, ejecutar y destruir laboratorios en Arch o AWS con setup/check/teardown |

## Agentes que las usan

| Agente | Skills precargadas | Cómo se abre |
|---|---|---|
| [profesor](../agents/profesor.md) | ensenar-leccion, escenario, laboratorio | `claude --agent profesor` |
| [evaluador](../agents/evaluador.md) | escenario, laboratorio | `claude --agent evaluador` (en otra sesión) |
