'''from turtle import *
import turtle
from time import sleep
turt=turtle.Turtle()
turt.shape("turtle")
turt.color("red","green")
win=turtle.Screen()
win.bgcolor("black")
turt.forward(100)
sleep(0.5)
turt.backward(200)
turtle.colormode(255)
win.bgcolor(50,90,70)
win.title("Shahid")
done()'''
from turtle import *
import turtle
from time import sleep
tut=turtle.Turtle()  #creating  an object for shape--------->>>>>
tut.setheading(90)
win=turtle.Screen()   #creating  an object for bg--------->>>>>
#win.bgpic("Python Turtle\WhatsApp Image 2021-12-07 at 12.40.18 AM (1).gif") #---bg(own pic)
win.title("my first turtle")
tut.shape("triangle")  #declaring shape on window
tut.color("green")     #colour of shape
win.bgcolor("black")   #colour of bg
tut.forward(200)    #move shape forward   
tut.setheading(180)  
tut.backward(200)     #move shape backward
tut.setheading(270)
tut.forward(200)
tut.setheading(360)
tut.backward(200)
tut.right(45)
tut.left(60)
tut.backward(100)
tut.dot()     #drawing dot at the end
done()       #to make window steady