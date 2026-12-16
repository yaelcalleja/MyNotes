# systemd-unit-rota

Objetivo: `linux-systemd-unit-diagnostico` (sugerido: diagnosticar y corregir un unit file de usuario usando las herramientas de systemd)
Entorno: Arch, nivel usuario (sin root)
Tiempo: 20-30 min
Prerrequisitos: sesión con systemd de usuario (`systemctl --user status` responde)
Nota relacionada: `Linux/06.3 - Estructura de Unit Files, Variables y Templates.md`

## Escenario

Heredaste la máquina de un compañero que se fue. Dejó un servicio de usuario, `lab-latido`, que debe escribir la hora actual (epoch) en `~/.local/share/lab-latido/ultimo` cada 5 segundos y arrancar solo cada vez que inicias sesión. Según él "ya estaba listo". No funciona, y el equipo de monitoreo depende de ese archivo.

Haz que funcione de forma permanente. Cuando termines, debes poder explicar qué estaba mal en cada pieza y cómo lo detectaste.

## Restricciones (check.sh las verifica)

- Sin root: el servicio se queda como servicio de usuario, en `~/.config/systemd/user/`.
- No reescribas el script desde cero: corrige lo que haga falta. Debe poder ejecutarse por sí mismo, sin anteponer un intérprete en el unit.
- El servicio debe arrancar al iniciar sesión, no solo ahora.

## Empezar

```bash
bash labs/linux/systemd-unit-rota/setup.sh
```

Cuando creas que está listo: `bash labs/linux/systemd-unit-rota/check.sh`. Al terminar: `bash labs/linux/systemd-unit-rota/teardown.sh`.
