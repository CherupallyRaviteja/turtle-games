from turtle import Turtle,Screen
import random
def rad_colour():
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    rgb=(r,g,b)
    return rgb
t=Turtle()
s=Screen()
print(t)
s.colormode(255)
t.shape("classic")
t.speed("fastest")
for i in range(75):
    t.color(rad_colour())
    t.circle(100)
    t.left(5)
s.exitonclick()