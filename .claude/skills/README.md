# .claude/skills

Skills del harness: procedimientos reutilizables que un agente carga cuando la tarea coincide con su descripción.

## Formato

Una carpeta por skill, con un `SKILL.md` dentro:

```
.claude/skills/
└── <nombre-skill>/
    ├── SKILL.md        obligatorio
    └── scripts/ …      opcional (scripts de apoyo)
```

`SKILL.md`:

```markdown
---
name: nombre-skill
description: Qué hace y cuándo usarla (el agente decide con esta línea).
---

# Instrucciones
Pasos concretos, referenciando `AGENTS.md` y `docs/ARCHITECTURE.md` cuando aplique.
```

## Skills

| Skill | Descripción |
|---|---|
| [vault-check](vault-check/SKILL.md) | Valida enlaces, MOC, notas huérfanas, nombres y tags del vault |
| [frontmatter-nota](frontmatter-nota/SKILL.md) | Normaliza el frontmatter de cada nota al formato base, con diff y aprobación |
| [verificar-nota](verificar-nota/SKILL.md) | Contrasta una nota con fuentes oficiales, corrige lo mínimo y reporta cada cambio con su fuente |
| [complementar-nota](complementar-nota/SKILL.md) | Añade lo que el examen pregunta y la nota no dice: rellena marcadores de Exam Hint, temas faltantes (máx. 5 por nota) y notas vacías o nuevas, con fuentes oficiales |
