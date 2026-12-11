namespace SpriteKind {
    export const Snowflake = SpriteKind.create()
}
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (leftie.y >= 100) {
        leftie.vy = -120
    }
    if (rightie.y >= 100) {
        rightie.vy = -120
    }
})
// Atrapar copos
sprites.onOverlap(SpriteKind.Player, SpriteKind.Snowflake, function (player2, snowflake) {
    info.changeScoreBy(1)
    snowflake.destroy(effects.disintegrate, 100)
})
let vx = 0
let snowflake: Sprite = null
let rightie: Sprite = null
let leftie: Sprite = null
// Fondo
scene.setBackgroundColor(15)
// Jugador izquierdo
leftie = sprites.create(assets.image`leftie`, SpriteKind.Player)
leftie.setPosition(50, 100)
// Jugador derecho
rightie = sprites.create(assets.image`rightie`, SpriteKind.Player)
rightie.setPosition(110, 100)
// Marcador
info.setScore(0)
// Salto
leftie.ay = 300
rightie.ay = 300
// Simular suelo
forever(function () {
    if (leftie.y > 100) {
        leftie.y = 100
        leftie.vy = 0
    }
    if (rightie.y > 100) {
        rightie.y = 100
        rightie.vy = 0
    }
})
// Crear copos de nieve
game.onUpdateInterval(300, function () {
    snowflake = sprites.create(img`
        . . 1 . . 
        . 1 1 1 . 
        1 1 1 1 1 
        . 1 1 1 . 
        . . 1 . . 
        `, SpriteKind.Snowflake)
    vx = randint(-125, 125)
    snowflake.setVelocity(vx, 0)
    snowflake.y = randint(30, 80)
    if (vx > 0) {
        snowflake.x = 0
    } else {
        snowflake.x = 160
    }
    snowflake.setFlag(SpriteFlag.AutoDestroy, true)
})
