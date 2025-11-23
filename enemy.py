from turtle import Turtle
import random
class Enemy:
    def __init__(self):
        self.enemies=[]
        
    def createEnemy(self):
        t=Turtle()
        t.shape('turtle')
        t.color('white')
        t.penup()
        x=random.randint(-280,280)
        t.setpos(x,300)
        t.setheading(270)
        self.enemies.append(t)
    def moveEnemy(self):
        for enemy in self.enemies:
            enemy.forward(1)
    def EnemycollidedWithBullet(self,bullets):
        for enemy in self.enemies:
            for bullet in bullets:
                if enemy.distance(bullet)<=20:
                    enemy.setpos(1000,1000)
                    self.enemies.remove(enemy)
    def isGameOver(self):
        for enemy in self.enemies:
            if enemy.ycor()<=-300:
                return True
        return False
    
                    
                    