from turtle import Turtle,Screen
import random
s=Screen()
colors=["blue","red","yellow","green","grey","pink","orange","black"]
y=[-200,-150,-100,-50,0,50,100,150,200]
at=[]
for i in range(0,8):
    t=Turtle(shape="turtle")
    print(t)
    t.color(colors[i])
    t.penup()
    t.setposition(-280,y[i])
    t.pendown()
    at.append(t)
bet=s.textinput("Make Your Bet ","Which Coloured Turtle Will Win the Race :-")
flag=True
while flag==True:
    i=-1
    for tur in at:
        dist=random.randint(0,11)
        tur.forward(dist)
        i+=1
        if tur.xcor()>320:
            flag=False
            break
if bet==colors[i]:
    tur.hideturtle()
    tur.penup()
    tur.goto(-280,250)
    tur.pendown()
    tur.write("***********you won!************",font=("Verdana", 20, "bold"))
else:
    tur.hideturtle()
    tur.penup()
    tur.goto(-280,250)
    tur.pendown()
    tur.write("***********haaaaaa!!************",font=("Verdana",20, "bold"))
s.exitonclick()
