from turtle import *
import turtle
tut=turtle.Turtle()
tut.shape("arrow")
tut.speed(0)
bg=turtle.Screen()
bg.bgcolor("white")
x=5
for i in range(25):
    if i%2==0:
        tut.color("green")
    elif i%3==0:
        tut.color("blue")
    elif i%5==0:
        tut.color("red")
    tut.circle(i*10)
    tut.penup()
    tut.goto(0,-i*10)
    tut.down()
for i in range(400):
    tut.up()
    tut.goto(0,5)
    tut.down()
    tut.left(i)
    tut.fd(250)
    tut.rt(i)
done()
    

