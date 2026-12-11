# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones
[semánticas](https://semver.org/lang/es/). Los pendientes y bugs conocidos están en [TODO.md](TODO.md).

Categorías: **Añadido** (funciones nuevas), **Cambiado** (comportamiento o estructura),
**Corregido** (bugs) y **Eliminado**.

## [Sin publicar]

### Añadido
- Efectos de sonido: melodía al atrapar un copo blanco y melodía de caída al tocar uno rojo.

## [0.5] - 2026-12-11

### Añadido
- Copos rojos (1 de cada 3): tocarlos quita una vida. Los blancos siguen sumando 1 punto al atraparlos.

### Cambiado
- El copo rojo usa el asset `snowflake3` (rama `red-snowflake`, integrado en `images.g.ts` e `images.g.jres`) en vez de un bitmap en `main.py`.
- Las vidas ya no se pierden por dejar pasar copos: solo se pierden al tocar uno rojo.

## [0.4] - 2026-12-11

### Añadido
- Dificultad progresiva: cada 10 puntos los copos aumentan su velocidad (máximo 250).

## [0.3] - 2026-12-11

### Añadido
- Vidas: 3 vidas; se pierde una al salir un copo sin atrapar y la partida acaba al llegar a 0.

## [0.2] - 2026-12-11

### Añadido
- Temporizador: la duración de la partida está en la constante `DURACION` (15 s).

## [0.1] - 2026-12-11

### Cambiado
- `main.py` sigue el juego original del tutorial: personaje activo que rebota en las plataformas, balancín que cambia de imagen (`tiltRight`, `tiltLeft`, `lessTilt`) al chocar, copos como proyectiles y cuenta atrás de 15 s.
- Posiciones iniciales de `leftie` (20, 7) y `rightie` (140, 104), como en el tutorial.
- Suelo en `y = 104` para ambos sprites.
- El salto se activa desde el suelo (`bottom >= 104`) con `vy = -250`.
- `pxt.json`: `name` coincide con el nombre del repo.

### Eliminado
- `main.ts`: el proyecto se programa solo en Python (`main.py`).
- `tutorial.custom.ts`: su lógica pasa a `main.py` y se quita de `files` en `pxt.json`.
