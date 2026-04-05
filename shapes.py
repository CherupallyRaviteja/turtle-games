from turtle import Turtle,Screen
import random
t=Turtle()
s=Screen()
print(t)
t.width(3)
colors=["blue","red","yellow","green","grey","hotpink","orange","black"]
t.shape("classic")
for i in range(3,11):
    angle=360/i
    t.color(random.choice(colors))
    #t.begin_fill()
    for j in range(i):
        t.forward(80)
        t.right(angle)
    #t.end_fill()
print(s.canvheight)
s.exitonclick()