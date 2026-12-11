# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones
[semánticas](https://semver.org/lang/es/). Los pendientes y bugs conocidos están en [TODO.md](TODO.md).

Categorías: **Añadido** (funciones nuevas), **Cambiado** (comportamiento o estructura),
**Corregido** (bugs) y **Eliminado**.

## [Sin publicar]

### Añadido
- Balancín (`seesaw`) en `main.py`: cambia de imagen (`tiltRight`, `tiltLeft`, `lessTilt`) cada 2 s y al pulsar A.

### Cambiado
- Posiciones iniciales de `leftie` (20, 7) y `rightie` (140, 104), como en el tutorial.
- Suelo en `y = 104` para ambos sprites.
- El salto se activa desde el suelo (`bottom >= 104`) con `vy = -250`.
- `pxt.json`: `name` coincide con el nombre del repo.

### Eliminado
- `main.ts`: el proyecto se programa solo en Python (`main.py`).
