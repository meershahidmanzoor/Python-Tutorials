from turtle import *
import turtle
tut=turtle.Turtle()
tut.color("white")
tut.shape("arrow")
win=turtle.Screen()
win.bgcolor("black")
#tut.circle(100,180)     #semi-circle
#tut.circle(70,steps=3) #triangle
#tut.circle(70,steps=4)  #rhombus
#tut.circle(70,steps=5)  #pentagon
#tut.circle(70,steps=6)   #hexagon
'''tut.begin_fill()
tut.fillcolor("green")
tut.circle(100,90)
tut.circle(100,90)
tut.end_fill()
tut.begin_fill()
tut.fillcolor("yellow")
tut.circle(100,90)
tut.circle(100,90)
tut.end_fill()
tut.hideturtle()
done()'''
tut.begin_fill()
tut.fillcolor("yellow")
tut.circle(100,steps=8)
tut.end_fill()
tut.hideturtle()
done()