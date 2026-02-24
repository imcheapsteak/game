function death () {
    if (sprite.isTouching(enemy)) {
        game.gameOver()
    }
}
input.onButtonPressed(Button.A, function () {
    sprite.change(LedSpriteProperty.X, -1)
})
function enemy_move () {
    basic.pause(enemySpeed)
    if (enemy.get(LedSpriteProperty.Y) == 4) {
        game.addScore(1)
        increaseSpeed()
        enemy.set(LedSpriteProperty.X, randint(0, 4))
        enemy.set(LedSpriteProperty.Y, 0)
    } else {
        enemy.change(LedSpriteProperty.Y, 1)
    }
}
input.onButtonPressed(Button.B, function () {
    sprite.change(LedSpriteProperty.X, 1)
})
function increaseSpeed () {
    if (game.score() % 5 == 0 && game.score() != 0) {
        enemySpeed = enemySpeed - 100
    }
    if (game.score() >= 50) {
        game.gameOver()
    }
}
let enemySpeed = 0
let enemy: game.LedSprite = null
let sprite: game.LedSprite = null
sprite = game.createSprite(2, 4)
enemy = game.createSprite(randint(0, 4), 0)
enemySpeed = 1000
game.setScore(0)
basic.forever(function () {
    enemy_move()
    death()
})
