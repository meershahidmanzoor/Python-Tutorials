from turtle import *
import turtle
tut=turtle.Turtle()
tut.shape("arrow")
win=turtle.Screen()
tut.circle(60)
tut.goto(-2,0)
tut.begin_fill()
tut.fillcolor("blue")
tut.setheading(90)
tut.fd(42)
tut.setheading(180)
tut.fd(10)
tut.setheading(90)

tut.fd(12)

tut.right(90)
tut.fd(10)
tut.left(90)
tut.fd(20)

tut.circle(-10,90)
tut.fd(2)
tut.setheading(90)

tut.right(90)
tut.fd(20)#
tut.right(90)
tut.fd(12)
tut.right(90)
tut.fd(15)
tut.left(90)

tut.left(90)
tut.circle(-5,-90)
tut.right(180)
tut.fd(10)



tut.fd(3)###
tut.left(90)
tut.fd(12)
tut.right(90)
tut.fd(12)
tut.right(90)
tut.fd(12)
tut.left(90)
tut.fd(42)
tut.end_fill()
tut.hideturtle()
tut.up()
tut.goto(200,200)
tut.down()
style=('courier',20,'bold')
tut.write("Designed by Shahid",font=style,align='center')
done()