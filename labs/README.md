# labs/

Laboratorios del harness: práctica que se verifica con el estado real del sistema. Cómo se crean y usan: skill `laboratorio` (`.claude/skills/laboratorio/SKILL.md`).

## Uso

```bash
bash labs/<tema>/<lab>/setup.sh      # prepara (normalmente deja algo roto)
# ... resuelves ...
bash labs/<tema>/<lab>/check.sh      # PASS/FAIL por criterio; exit 0 solo si todo pasa
bash labs/<tema>/<lab>/teardown.sh   # limpia
```

Corren en el Arch Linux (o en AWS cuando el README lo indica). Nunca en el servidor Debian del trabajo.

## Índice

| Lab | Tema | Objetivo | Entorno | Tiempo |
|---|---|---|---|---|
| [systemd-unit-rota](linux/systemd-unit-rota/README.md) | Linux / systemd | `linux-systemd-unit-diagnostico` | Arch, nivel usuario | 20-30 min |
