from turtle import Turtle,Screen
import random,time
class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.shape("square")
        self.resizemode("user")
        self.color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
        self.left(180)
        self.shapesize(1,2,1)
        self.penup()
        self.setposition(280,random.randint(-200,200))
        self.showturtle()
def moveforward():
    if t.heading()==0:
        t.left(90)
        t.forward(25)
    elif t.heading()==180:
        t.right(90)
        t.forward(25)
    else:
        t.forward(25)
def movebackward():
    if t.heading()==180:
        t.right(90)
        t.backward(25)
    elif t.heading()==0:
        t.left(90)
        t.backward(25)
    else:
        t.backward(25)
def moveleft():
    if t.heading()==180:
        t.forward(25)
    elif t.heading()==0:
        t.left(180)
        t.forward(25)       
    else:
        t.left(90)
        t.forward(25)
def moveright():
    if t.heading()==0:
        t.forward(25)
    elif t.heading()==180:
        t.right(180)
        t.forward(25)  
    else:
        t.right(90)
        t.forward(25)
cars=[]
t=Turtle(shape="turtle")
t.hideturtle()
t.color("darkgreen")
t.left(90)
t.penup()
t.setposition(0,-270)
t.showturtle()
s=Screen()
s.setup(600,600)
s.colormode(255)
score=Turtle()
score.hideturtle()
score.penup()
score.color("black")
score.setposition(-270,260)
flag=True
scr=0
s.tracer(0)
while flag==True:
    car=Car()
    cars.append(car)
    for c in cars:
        if c.distance(t)<20:
            flag=False
            car.penup()
            car.hideturtle()
            car.color("black")
            car.goto(-90,0)
            car.write("GAME OVER",font=("times of roman",20, "bold"))
            break
    score.write("score :- {}".format(scr),font=("times of roman",12, "bold"))
    if t.ycor()>270:
        scr+=1
        score.clear()
        t.setposition(0,-270)
    else:
        s.update()
        for c in cars:
            c.forward(30)
        time.sleep(0.3)
        s.listen()
        s.onkey(moveforward,"Up")
        s.onkey(movebackward,"Down")
        s.onkey(moveleft,"Left")
        s.onkey(moveright,"Right")
s.exitonclick()