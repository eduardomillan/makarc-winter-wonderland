# Winter Wonderland (MakeCode Arcade)

## ¿Qué es?

En este juego aparecen copos de nieve que se desplazan por la pantalla y los personajes deben saltar para atraparlos. El jugador controla a los muñecos de nieve para conseguir la máxima puntuación posible. 

## Mecánica de juego

- Aparecen copos de nieve de forma continua.
- Los copos se generan en posiciones aleatorias.
- Los personajes pueden saltar para intentar atraparlos.
- Cada copo atrapado aumenta la puntuación.
- El objetivo principal es conseguir la mayor puntuación posible. 

## Conceptos de programación que enseña

El tutorial está diseñado para introducir al alumnado en varios conceptos fundamentales de la programación de videojuegos:

- Creación de sprites.
- Creación de proyectiles.
- Movimiento de objetos.
- Aleatoriedad (`pick random`).
- Temporizadores (`on game update every ... ms`) y cuenta atrás (`start countdown`).
- Variables.
- Detección de colisiones.
- Sistema de puntuación. 

## ¿Cuándo se pierde la partida?

En la versión oficial del tutorial:

- No hay vidas.
- No existe una condición de derrota por copos perdidos.
- No hay una condición de victoria definida.

## ¿Cuándo termina la partida?

La partida dura **15 segundos**: una cuenta atrás (`start countdown`) controla el tiempo. Al llegar a 0 aparece la pantalla de Game Over (`game over`) con la puntuación final.

Durante esos 15 segundos el jugador acumula puntos atrapando copos.

## Ideas para ampliarlo en clase

### 1. Temporizador

- La cuenta atrás ya dura 15 segundos. Cambiar su duración (p. ej. 30 o 60 segundos) y comprobar que la puntuación final se muestra al llegar a 0.

### 2. Sistema de vidas

- Comenzar con 3 vidas.
- Perder una vida cada vez que un copo salga de la pantalla sin ser atrapado.
- Finalizar la partida cuando las vidas lleguen a 0.

### 3. Copos buenos y malos

- Copos blancos: +1 punto.
- Copos rojos: -1 punto o pérdida de vida.

### 4. Dificultad progresiva

- Aumentar la velocidad de los copos cada 10 puntos.
- Reducir el tiempo entre apariciones.

### 5. Modo competitivo

- Dos jugadores.
- Gana quien consiga más puntos antes de que acabe el tiempo.

## Valor educativo

Es un proyecto especialmente adecuado para alumnado que se inicia en MakeCode Arcade porque permite trabajar:

- Pensamiento computacional.
- Variables.
- Eventos.
- Condicionales.
- Colisiones.
- Diseño de videojuegos.
- Mejora incremental de un proyecto existente.

Una actividad interesante consiste en entregar el juego básico y pedir al alumnado que implemente una condición de derrota, por ejemplo perder después de dejar escapar 10 copos.
