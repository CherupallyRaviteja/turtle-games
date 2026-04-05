from turtle import Turtle,Screen
import random
t1=Turtle(shape="turtle")
t2=Turtle(shape="turtle")
s=Screen()
print(t1)
print(t2)
t1.width(3)
t1.color("blue")
t2.width(3)
t2.color("green")
def forward1():
    t1.forward(25)
def backward1():
    t1.backward(25)
def left1():
    t1.left(30)
def right1():
    t1.right(30)
def forward2():
    t2.forward(25)
def backward2():
    t2.backward(25)
def left2():
    t2.left(30)
def right2():
    t2.right(30)
t1.penup()
t2.penup()
t1.setposition(-290,20)
t2.setposition(-290,-20)
t1.pendown()
t2.pendown()
s.listen()
s.onkey(forward1,"Up")
s.onkey(backward1,"Down")
s.onkey(left1,"Left")
s.onkey(right1,"Right")
s.onkey(forward2,"w")
s.onkey(backward2,"s")
s.onkey(left2,"d")
s.onkey(right2,"a")
s.exitonclick()