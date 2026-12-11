# AGENTS.md — Guía para agentes en proyectos MakeCode Arcade

Este repo (`makarc-winter-wonderland`) es un proyecto MakeCode Arcade basado en la plantilla de `makarc-chase-the-pizza`. Aquí está lo acordado y lo aprendido, para no repetir errores. Idioma de trabajo: **español**.

## 1. Reglas del usuario (no negociables)

1. **Se programa en Python** (`main.py`), y el código **debe ser compatible con bloques** de MakeCode
   Arcade: cualquier construcción que no se convierta a bloque (bloque gris de código) es un defecto.
2. Toda mejora o cambio se **documenta en `README.md`** (secciones *Mejoras*, *Variables* y *Notas técnicas*;
   antes estaba en `docs/MEJORAS.md`, ya integrado). Si se añade o cambia una variable, constante, función
   o manejador de `main.py`, actualizar también la sección *Variables* del README.
   Cada cambio se anota además en `CHANGELOG.md` (bajo *Sin publicar*) y los bugs, comprobaciones
   pendientes e ideas se llevan en `TODO.md`, ambos con las convenciones de la **sección 8**.
3. **Commit y push solo cuando el usuario lo pida.** No hacer push por iniciativa propia.
4. El **nombre del proyecto** (`name` en `pxt.json`) debe coincidir con el nombre del repo.
5. `preferredEditor` en `pxt.json` es `"blocksprj"` (el usuario lo quiere abriendo en Bloques).
6. Sin atribuciones en mensajes de commit.
7. Informar con honestidad de lo que NO se ha podido verificar (p. ej. la conversión a bloques).

## 2. Stack y comandos

- Herramienta: CLI de MakeCode, `npm install -g makecode` (comando `mkc`). Target `arcade` v4.1.33.
- `mkc build -j` → compila a JavaScript (lo que usa el simulador).
- `mkc build` → compilación nativa (genera `built/n3/binary.hex`).
- `mkc serve --port 7777` → simulador local en http://localhost:7777.
- `built/`, `pxt_modules/` y similares están en `.gitignore`.
- **Cuidado:** `pkill -f "mkc serve"` mata tu propia shell porque el comando contiene ese texto.
  Usa `pkill -f "[m]kc serve"` en una llamada aparte, o lanza `mkc serve` con `nohup ... &`.

## 3. Archivos del proyecto y `preferredEditor` (lección clave)

`preferredEditor` indica en qué editor abre el proyecto MakeCode: `blocksprj` = Bloques,
`pyprj` = Python, `tsprj` = JavaScript.

**Trampa descubierta:** con `blocksprj` y **solo `main.py`** (sin `main.blocks` ni `main.ts`) el
compilador **ignora `main.py`**. `mkc build` dice "Build OK" pero el programa sale **vacío** (pantalla
negra en el simulador). Es un falso positivo. Para comprobar que el código se compila de verdad:
`grep -c "<función_tuya>" built/binary.js` debe ser > 0.

Reglas derivadas:
- Con `blocksprj`, el repo debe contener **`main.blocks` + `main.ts` + `main.py`**, y los tres
  listados en `files` de `pxt.json`. Esos archivos **los genera MakeCode** (no se escriben a mano).
- Con `pyprj`, basta `main.py`: `mkc build -j` compila bien. El `mkc build` nativo falló con
  `no magic` con `pyprj` (problema de la CLI, no del código).
- No añadir a `files` un `main.blocks` que no exista: `mkc build` falla con `ENOENT`.
- No poner `main.ts`/`main.blocks` en `.gitignore`: son archivos del proyecto que MakeCode
  regenera y sube a GitHub al guardar.
- Si falta `main.blocks`, MakeCode **no muestra el selector Blocks/Python/JavaScript**.

### Cómo obtener `main.blocks` correcto
No se puede generar de forma fiable a mano ni desde la CLI. Procedimiento que funcionó:
1. En arcade.makecode.com: **New Project** → cambiar a **Python** → pegar `main.py`.
2. Pulsar **Blocks** y comprobar que no hay bloques grises.
3. Subir a un repo de GitHub aparte con el icono de GitHub (**Create repository**), p. ej.
   `makarc-winter-wonderland-2`.
4. Clonarlo (`git clone`) y traer a este repo `main.blocks`, `main.ts`, `main.py` y la lista `files`
   de `pxt.json`. Revisar `grep -o 'type="[^"]*"' main.blocks | sort | uniq -c`: no debe aparecer
   `typescript_statement` (= bloque gris).
5. Conservar o recoger `images.g.jres` / `images.g.ts` (si el proyecto nuevo no tiene el asset,
   usar el de este repo; el dibujo puede diferir) y recompilar.

MakeCode **reescribe `main.py`** al pasar por bloques (reordena declaraciones, cambia nombres
`on_overlap` → `on_on_overlap`…). La versión generada por MakeCode es la que manda en `blocksprj`.

### MakeCode cambia `pxt.json` al guardar (¡revisar tras cada pull de MakeCode!)
Al subir cambios desde MakeCode (icono de GitHub) ocurrió esto sin que nadie lo pidiera:
- **`preferredEditor` volvió a `"pyprj"`** (al editar en el editor de Python). El usuario quiere
  `"blocksprj"`. Con `pyprj`, `mkc build` nativo falla con `no magic`.
- **Desapareció `"version": "0.9.0"`**, de modo que el tag `v0.9.0` ya no coincidía con `pxt.json`.
Después de cada `git pull` de cambios hechos desde MakeCode: `git diff <anterior> HEAD -- pxt.json`,
restaurar `preferredEditor` y `version`, y recompilar. Para versionar: campo `version` en semver
(`0.9.0`) + tag anotado `v0.9.0`. El workflow `makecode-release.yml` solo corre al crear una Release.

### Editar `main.py` a mano no basta con `blocksprj`
Con `blocksprj` MakeCode considera fuente `main.blocks`; `main.ts`/`main.py` se regeneran desde
ellos y `mkc` compila `main.ts`. Si se cambia solo `main.py`, **los cambios no se compilan y MakeCode
los perderá**. Tras cambiar el juego en `main.py`: pegarlo en MakeCode (proyecto nuevo o el del repo),
comprobar bloques, y traer de vuelta `main.blocks` + `main.ts` + `main.py`. Mientras tanto, para probar
en local el `main.py` nuevo, poner `pyprj` **temporalmente** y volver a `blocksprj` antes de commitear.

## 4. Código Python compatible con bloques

Usar (confirmado en el código fuente de la librería con `//% block` / `blockId`):
- Manejadores a nivel de módulo: `sprites.on_overlap(...)` con `def` de primer nivel.
- Variables globales con `global x` dentro de los manejadores que las asignan.
- `info.set_life/change_life_by`, `info.start_countdown(info.countdown() + n)`, `game.splash(t, s)`,
  `sprite.follow(otro, vel)`, `set_stay_in_screen(True)`, `sprite.say_text(txt, ms, False)`,
  `sprite.lifespan = ms`, `sprite.start_effect(...)`, `scene.camera_shake(...)`,
  `sprite.destroy(efecto, ms)`, `game.runtime()`.
- Sonido: `music.play(music.melody_playable(music.ba_ding), music.PlaybackMode.UNTIL_DONE)`.
- Tipos de sprite propios: `@namespace class SpriteKind: Bonus = SpriteKind.create()`.
- Funciones propias **sin parámetros** (`def place_enemy_far_from_monkey():`), que acceden a globales.
- Posiciones aleatorias con enteros: `randint(8, scene.screen_width() - 8)`.
- Constantes como variables globales en MAYÚSCULAS al inicio (se convierten en bloques "set").

Evitar (no se convierten bien a bloques):
- **Nunca usar `music.play(..., UNTIL_DONE)` dentro de un manejador de solape** (`on_overlap`): Arcade
  ejecuta el manejador en paralelo y mantiene la pareja de sprites marcada como "ya solapando" hasta
  que el manejador termina. Con `UNTIL_DONE` los objetos tocados (corazón, pizza dorada) tardan ~1 s en
  desaparecer y el mono puede cruzar una pizza sin comerla. Usar
  `music.PlaybackMode.IN_BACKGROUND`, y hacer `destroy`/`set_position` cuanto antes. En general:
  manejadores de solape cortos y sin esperas (`pause`, sonidos bloqueantes).
- Funciones con parámetros de tipo `Sprite` (los bloques solo admiten número/texto/booleano/array).
- `def` anidados dentro de manejadores, `lambda`.
- `return` dentro de manejadores, operador ternario `a if c else b` → usar `if/else`.
- `music.x.play()` → usar `music.play(...)`.
- `timer.after(...)` (no existe en Arcade core) → usar `game.runtime()` o `control.run_in_parallel`
  solo si es imprescindible.
- **Variable asignada por primera vez dentro de un `if`**: pxt-py la declara antes como
  `let x: Tipo;`, que se muestra como bloque gris (`typescript_statement`). Solución: mover esa
  creación a una función propia (`def spawn_bonus():`) para que la primera asignación esté al
  nivel superior de la función.
- `global x` para una variable que no existe a nivel de módulo → error `No binding found for global variable`.
- **Imágenes: usar `img("""...""")` en línea** en vez de `assets.image("""Monkey""")`. Un `main.py`
  que referencia un asset solo funciona si existen `images.g.jres`/`images.g.ts`; al pegarlo en un
  proyecto nuevo el asset falta (el bloque queda con la imagen `null`).

## 5. Cómo verificar (sin navegador del usuario)

- La extensión Claude in Chrome puede no estar conectada. Alternativa: Chromium headless +
  CDP con Node (`node --experimental-websocket script.mjs`): abrir `http://localhost:7777`, pulsar
  `z` (botón A) para pasar el splash, mantener flechas, y `Page.captureScreenshot`.
- Con `--virtual-time-budget` y `--screenshot` solo se ve el primer pantallazo (splash).
- `https://arcade.makecode.com/#github:usuario/repo` exige iniciar sesión en GitHub: no hacerlo.
  Inyectar un proyecto con `postMessage` (`controller=1`) no funcionó.
- Si la pantalla del simulador sale negra: probable programa vacío (ver sección 3), no un fallo del juego.
- **`game.on_update` se ejecuta también durante `game.splash`**: si el manejador usa sprites que aún
  no existen (p. ej. `monkey`), el juego se queda en el splash sin cerrarlo. Guardar el acceso
  con `if monkey:` solo en código de depuración; el código final no debe tocar sprites ahí hasta que
  existan.
- Un subtítulo largo en `game.splash` se desplaza y se corta ("A = turl"): máximo ~17 caracteres.
- Para probar lógica sin jugar: variante temporal de `main.py` que llama a los manejadores desde
  `on_update` (p. ej. `on_overlap_food(monkey, pizza)` cada 700 ms, con `HEART_EVERY` bajo) y
  capturas de pantalla. **Restaurar el `main.py` real** después (guardar copia antes).
- Poner una pizza justo delante del mono dentro del manejador de solape no sirve para probar: el
  mono la rebasaba sin volver a disparar el evento.
- Antes de compilar, mirar `git diff --stat`: una vez `main.py` apareció sobrescrito con 2 bytes
  ("En") por una edición externa y se perdieron cambios sin commitear. Commitear a menudo en local.

## 7. Checklist para un proyecto nuevo basado en este

1. Copiar el repo, cambiar `name` en `pxt.json` al nombre del repo nuevo y actualizar el README.
2. Escribir el juego en `main.py` con las reglas de la sección 4 e imágenes en línea.
3. Probar con `pyprj` + `mkc build -j` y `grep` en `built/binary.js`; ejecutar en el simulador.
4. Generar `main.blocks`/`main.ts` con MakeCode (sección 3), verificar que no hay bloques grises,
   y dejar `preferredEditor` en `blocksprj` con los tres archivos listados en `files`.
5. Copiar `CHANGELOG.md` y `TODO.md` como plantilla (sección 8): vaciar las entradas del juego anterior y
   dejar las convenciones.
6. Documentar en el `README.md` (mejoras + lista de variables) y commitear/pushear solo cuando el usuario lo pida.

## 8. Convenciones de CHANGELOG y TODO (reutilizables en otros proyectos)

El usuario las quiere también como material para enseñar al alumnado: **mantenerlas tal cual** y
referenciarlas desde otros proyectos (`makarc-winter-wonderland` es la plantilla).

### CHANGELOG.md
- Estándar real: [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) + versiones
  [semánticas](https://semver.org/lang/es/) (`0.9.1`). Versiones de la más nueva a la más antigua.
- Categorías (en español): **Añadido**, **Cambiado**, **Corregido**, **Eliminado**.
- Los cambios en curso van en `## [Sin publicar]`. Al sacar versión: renombrarlo a `## [X.Y.Z] - AAAA-MM-DD`,
  abrir un `[Sin publicar]` vacío, subir `version` en `pxt.json` (el commit del tag lleva ese valor) y
  crear el tag anotado `vX.Y.Z`.
- Al final, enlaces de comparación entre tags (`compare/vA...vB`).

### TODO.md
- **No hay estándar para los TODO** (solo costumbres: listas `- [ ]` en Markdown, el formato `todo.txt`,
  etiquetas `TODO`/`FIXME` en comentarios, o Issues de GitHub). Usamos una convención propia, alineada
  con el CHANGELOG para que cada pendiente pase a él sin reescribirlo:

  `- [ ] [Categoría] (prioridad) **Título corto.** Detalle.`

- Categoría = la del CHANGELOG (`[Añadido]`, `[Cambiado]`, `[Corregido]`, `[Eliminado]`) más
  `[Verificar]` para comprobaciones pendientes (si salen bien se marcan y se borran; si fallan pasan a
  `[Corregido]`).
- Prioridad: `(alta)` rompe el juego o hace perder trabajo, `(media)`, `(baja)` cosmético o idea.
  Las asigna el agente como propuesta; el usuario las ajusta.
- Orden: dentro de cada sección, de mayor a menor prioridad. Secciones: bugs, por verificar, nuevas
  funcionalidades (primero las **pedidas por el usuario**, luego las **ideas** sin decidir) y cambios
  técnicos.
- Al terminar un pendiente: `[x]`, copiarlo al CHANGELOG bajo *Sin publicar* en su categoría y borrarlo
  del TODO. Detalle completo y ejemplo en la cabecera de `TODO.md`.
- Las peticiones del usuario ("anota esto en el TODO") se apuntan con su categoría y prioridad, con
  cómo podrían hacerse y las preguntas abiertas, **sin implementarlas** hasta que lo pida.
