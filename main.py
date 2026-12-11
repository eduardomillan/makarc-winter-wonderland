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

leftie.set_position(20, 7)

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

rightie.set_position(140, 104)

# Balancín: cambia de posición cada 2 segundos o al pulsar A
TILTS = ["tiltRight", "tiltLeft", "lessTilt"]
tilt_index = 0
seesaw = sprites.create(assets.image(TILTS[0]), SpriteKind.default)
seesaw.bottom = 120


def change_tilt():
    global tilt_index
    tilt_index = (tilt_index + 1) % 3
    seesaw.set_image(assets.image(TILTS[tilt_index]))


game.on_update_interval(2000, change_tilt)

# Marcador
info.set_score(0)

# Salto
leftie.ay = 300
rightie.ay = 300


def on_a_pressed():
    if leftie.bottom >= 104:
        leftie.vy = -250

    if rightie.bottom >= 104:
        rightie.vy = -250

    change_tilt()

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

    if leftie.y > 104:
        leftie.y = 104
        leftie.vy = 0

    if rightie.y > 104:
        rightie.y = 104
        rightie.vy = 0

forever(on_forever)