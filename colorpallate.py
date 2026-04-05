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
t.penup()
t.setposition(-300,-200)
t.pendown()
for i in range(360):
    if t.xcor()>290:
        t.penup()
        t.sety(t.ycor()+50)
        t.setx(-300)
        t.pendown()
    elif t.ycor()>200:
        t.penup()
        t.fillcolor(rad_colour())
        t.begin_fill()
        t.circle(12)
        t.end_fill()
        t.penup()
        t.forward(60)
        t.pendown()
s.exitonclick()