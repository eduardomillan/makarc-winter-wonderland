@namespace
class SpriteKind:
    Snowflake = SpriteKind.create()


# Fondo
scene.set_background_color(15)

# Jugador izquierdo
leftie = sprites.create(img("""
    . . . 5 5 . . .
    . . 5 1 1 5 . .
    . . 5 1 1 5 . .
    . . . 5 5 . . .
    . . 5 5 5 5 . .
    . 5 5 5 5 5 5 .
    . . 5 5 5 5 . .
    . . . 5 5 . . .
"""), SpriteKind.player)

leftie.set_position(50, 100)

# Jugador derecho
rightie = sprites.create(img("""
    . . . 5 5 . . .
    . . 5 1 1 5 . .
    . . 5 1 1 5 . .
    . . . 5 5 . . .
    . . 5 5 5 5 . .
    . 5 5 5 5 5 5 .
    . . 5 5 5 5 . .
    . . . 5 5 . . .
"""), SpriteKind.player)

rightie.set_position(110, 100)

# Marcador
info.set_score(0)

# Salto
leftie.ay = 300
rightie.ay = 300


def on_a_pressed():
    if leftie.y >= 100:
        leftie.vy = -120

    if rightie.y >= 100:
        rightie.vy = -120

controller.A.on_event(
    ControllerButtonEvent.PRESSED,
    on_a_pressed
)


# Atrapar copos
def on_overlap(player, snowflake):
    info.change_score_by(1)
    snowflake.destroy(effects.disintegrate, 100)

sprites.on_overlap(
    SpriteKind.player,
    SpriteKind.Snowflake,
    on_overlap
)


# Crear copos de nieve
def create_snowflake():

    snowflake = sprites.create(img("""
        . . 1 . .
        . 1 1 1 .
        1 1 1 1 1
        . 1 1 1 .
        . . 1 . .
    """),
    SpriteKind.Snowflake)

    vx = randint(-125, 125)
    snowflake.set_velocity(vx, 0)

    snowflake.y = randint(30, 80)

    if vx > 0:
        snowflake.x = 0
    else:
        snowflake.x = 160

    snowflake.set_flag(SpriteFlag.AUTO_DESTROY, True)

game.on_update_interval(
    300,
    create_snowflake
)


# Simular suelo
def on_forever():

    if leftie.y > 100:
        leftie.y = 100
        leftie.vy = 0

    if rightie.y > 100:
        rightie.y = 100
        rightie.vy = 0

forever(on_forever)