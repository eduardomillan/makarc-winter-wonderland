@namespace
class SpriteKind:
    Snowperson = SpriteKind.create()
    Active = SpriteKind.create()
# Copos blancos: el activo los atrapa y suma 1 punto

def on_on_overlap(sprite2, other_sprite):
    other_sprite.destroy()
    info.change_score_by(1)
    music.play(music.melody_playable(music.pew_pew),
        music.PlaybackMode.UNTIL_DONE)
sprites.on_overlap(SpriteKind.Active, SpriteKind.projectile, on_on_overlap)

# Salto del activo con el botón A

def on_a_pressed():
    if active.bottom < 33:
        active.vy = 250
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

# Fin de la cuenta atrás

def on_countdown_end():
    game.game_over(True)
info.on_countdown_end(on_countdown_end)

# Rebote en las plataformas y cambio de personaje activo

def on_hit_wall(sprite, location):
    global active
    sprite.vy = 0
    if tiles.tile_at_location_equals(location, assets.tile("""
        platform1
        """)):
        active = rightie
        sprite.set_kind(SpriteKind.Snowperson)
        seesaw.set_image(assets.image("""
            tiltLeft
            """))
    elif tiles.tile_at_location_equals(location, assets.tile("""
        platform2
        """)):
        active = leftie
        sprite.set_kind(SpriteKind.Snowperson)
        seesaw.set_image(assets.image("""
            lessTilt
            """))
    active.vy = -250
    active.set_kind(SpriteKind.Active)
scene.on_hit_wall(SpriteKind.Active, on_hit_wall)

def on_life_zero():
    game.game_over(False)
info.on_life_zero(on_life_zero)

# Copos rojos: tocarlos quita una vida

def on_on_overlap2(sprite22, other_sprite2):
    other_sprite2.destroy()
    info.change_life_by(-1)
    music.play(music.melody_playable(music.power_down),
        music.PlaybackMode.UNTIL_DONE)
sprites.on_overlap(SpriteKind.Active, SpriteKind.enemy, on_on_overlap2)

snowflake: Sprite = None
rojo = False
velocidad = 0
seesaw: Sprite = None
active: Sprite = None
rightie: Sprite = None
leftie: Sprite = None
# Fondo y mapa
scene.set_background_color(8)
tiles.set_current_tilemap(tilemap("""
    level1
    """))
# Personajes (solo el activo puede saltar y rebotar)
leftie = sprites.create(assets.image("""
    leftie
    """), SpriteKind.Active)
leftie.set_position(20, 7)
rightie = sprites.create(assets.image("""
    rightie
    """), SpriteKind.Snowperson)
rightie.set_position(140, 104)
active = leftie
# Balancín: cambia de imagen cuando el activo cae sobre una plataforma
seesaw = sprites.create(assets.image("""
    tiltRight
    """), SpriteKind.player)
seesaw.bottom = 120
# Temporizador: duración de la partida en segundos
DURACION = 15
# Inicio
info.set_life(3)
game.splash("Press the (A) button to", "jump and catch snowflakes!")
info.start_countdown(DURACION)
# Crear copos de nieve que vuelan desde un lateral

def on_update_interval():
    global velocidad, rojo, snowflake
    # Dificultad progresiva: cada 10 puntos los copos van más rápidos (máximo 250)
    velocidad = min(125 + Math.idiv(info.score(), 10) * 20, 250)
    rojo = randint(1, 3) == 1
    if rojo:
        imagen = assets.image("""
            snowflake3
            """)
    else:
        imagen = simplified.choose_random_image(assets.image("""
                snowflake2
                """),
            assets.image("""
                snowflake1
                """))
    snowflake = sprites.create_projectile_from_side(imagen, randint(0 - velocidad, velocidad), 0)
    if rojo:
        snowflake.set_kind(SpriteKind.enemy)
    snowflake.y = randint(30, 80)
game.on_update_interval(300, on_update_interval)
