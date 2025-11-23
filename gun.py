from turtle import Turtle

INITIAL_POSITIONS=[
    (0,-240),
    (0,-260),
    (0,-280),  
]
class Gun:
    def __init__(self):
        self.gun_segments=[]
        self.bullets=[]
        self.createGun()
    def createGun(self):
        for i  in range(0,len(INITIAL_POSITIONS)):
            t=Turtle()
            t.shape('square')
            t.color('white')
            t.penup()
            t.setpos(INITIAL_POSITIONS[i])
            t.shapesize(stretch_len=i+1)
            self.gun_segments.append(t)
    def moveRight(self):
        for segment in self.gun_segments:
            segment.forward(10)
    def moveLeft(self):
        for segment in self.gun_segments:
            segment.backward(10)
            
    def shoot(self):
        tip=self.gun_segments[0]
        x=tip.xcor()
        y=tip.ycor()
        t=Turtle()
        t.shape('circle')
        t.color('red')
        t.penup()
        t.setpos(x,y)
        t.setheading(90)
        self.bullets.append(t)
    def moveBullets(self):
        for bullet in self.bullets:
            bullet.forward(20)