from turtle import *
import turtle
tut=turtle.Turtle()
win=turtle.Screen()
win.bgcolor("black")
tut.shape("triangle")
tut.color("white")
'''tut.forward(100)
tut.setheading(90)
tut.forward(100)
tut.setheading(180)
tut.forward(100)
tut.setheading(270)
tut.forward(100)
turtle.done()
i=0
while i<=270:
    tut.setheading(i)
    tut.fd(100)
    i=i+90'''
tut.begin_fill()
tut.fillcolor("green")
for i in range(4):
    tut.fd(100)
    tut.left(90)
tut.end_fill()
tut.hideturtle()
done()

print("square completed")