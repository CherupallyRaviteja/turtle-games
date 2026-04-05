from turtle import Turtle, Screen
import random
t=Turtle()
s=Screen()
print(t)
t.shape("classic")
t.width(3)
t.speed("fast")
colors=["blue","black"]
direct=[0,90,180,270]
while True:
    t.color(random.choice(colors))
    t.forward(25)
    t.setheading(random.choice(direct))
s.exitonclick()
