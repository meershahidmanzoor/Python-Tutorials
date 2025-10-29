from turtle import *
import turtle
tut = turtle.Turtle()
tut.color("white")
tut.shape("arrow")
win = turtle.Screen()
win.bgcolor("black")


def draw_circle(x, y, col, rad):
    tut.up()
    tut.goto(x,y)
    tut.down()
    tut.begin_fill()
    tut.fillcolor(col)
    tut.circle(rad)
    tut.end_fill()
    tut.hideturtle()

draw_circle(0,0,"green",50)
draw_circle(200,200,"red",50)
draw_circle(-200,200,"yellow",50)
draw_circle(-200,-200,"green",50)
draw_circle(200,-200,"orange",50)

done()