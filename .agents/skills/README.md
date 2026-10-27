# .agents/skills

Skills del harness: procedimientos reutilizables que un agente carga cuando la tarea coincide con su descripción.

## Formato

Una carpeta por skill, con un `SKILL.md` dentro:

```
.agents/skills/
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
| — | (vacío) |
