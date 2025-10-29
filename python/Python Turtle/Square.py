from turtle import *
import turtle
tut=turtle.Turtle()
tut.shape("triangle")
tut.color("white")
#tut.hideturtle()
win=turtle.Screen()
tut.speed(3)
win.bgcolor("black")
tut.begin_fill()
tut.fillcolor("green")
for i in range(4):
    tut.fd(100)
    tut.left(90)
tut.hideturtle()
tut.end_fill()
print("finally drawn a square")
done()