from turtle import *
import turtle
tut=turtle.Turtle()
tut.shape("arrow")
tut.color("black")
win=turtle.Screen()
win.title("2nd pattern")
def draw_circle(x,y,col,rad):
    tut.up()
    tut.goto(x,y)
    tut.down()
    tut.begin_fill()
    tut.fillcolor(col)
    tut.circle(rad)
    tut.end_fill()
    tut.hideturtle()
draw_circle(0,0,"green",50)
draw_circle(-100,0,"yellow",50)
draw_circle(-200,0,"black",50)
draw_circle(100,0,"yellow",50)
draw_circle(200,0,"black",50)






done()