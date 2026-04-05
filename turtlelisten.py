from turtle import Turtle,Screen
t=Turtle()
s=Screen()
print(t)
t.width(3)
t.shape("classic")
def forward():
    t.forward(25)
def backward():
    t.backward(25)
def left():
    t.left(30)
def right():
    t.right(30)
def clear():
    t.clear()
    t.penup()
    t.home()
    t.pendown()
s.listen()
s.onkey(forward,"Up")
s.onkey(backward,"Down")
s.onkey(left,"Left")
s.onkey(right,"Right")
s.onkey(clear,"c")
s.exitonclick()