enemySpeed = 0
enemy: game.LedSprite = None
sprite: game.LedSprite = None
sprite = game.create_sprite(2, 4)
enemy = game.create_sprite(randint(0, 4), 0)
enemySpeed = 1000
game.set_score(0)

def on_button_pressed_a():
    sprite.change(LedSpriteProperty.X, -1)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    sprite.change(LedSpriteProperty.X, 1)
input.on_button_pressed(Button.B, on_button_pressed_b)

def death():
    if sprite.is_touching(enemy):
        game.game_over()

def enemy_move():
    basic.pause(enemySpeed)
    if enemy.get(LedSpriteProperty.Y) == 4:
        game.add_score(1)
        increaseSpeed()
        enemy.set(LedSpriteProperty.X, randint(0, 4))
        enemy.set(LedSpriteProperty.Y, 0)
    else:
        enemy.change(LedSpriteProperty.Y, 1)

def increaseSpeed():
    global enemySpeed
    if game.score() % 5 == 0 and game.score() != 0:
        enemySpeed = enemySpeed - 100
    if game.score() >= 50:
        game.game_over()

def on_forever():
    enemy_move()
    death()
basic.forever(on_forever)

