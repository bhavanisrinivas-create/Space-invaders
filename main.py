from turtle import Screen
from gun import Gun
import time
from enemy import Enemy
import random
scr=Screen()
scr.tracer(0)
scr.bgcolor('black')
scr.setup(height=600,width=600)
gun=Gun()
enemy=Enemy()
scr.listen()
scr.onkeypress(key='Right',fun=gun.moveRight)
scr.onkeypress(key='Left',fun=gun.moveLeft)
scr.onkeypress(key='Up',fun=gun.shoot)
gameOver=False
while not gameOver:
    gun.moveBullets()
    time.sleep(0.05)
    scr.update()
    x=random.randint(1,100)
    if x%40==0:
        enemy.createEnemy()
    enemy.moveEnemy()
    
    #detecting collision between enemy and the bullet
    enemy.EnemycollidedWithBullet(gun.bullets)
    
    if enemy.isGameOver():
        gameOver=True
scr.exitonclick()