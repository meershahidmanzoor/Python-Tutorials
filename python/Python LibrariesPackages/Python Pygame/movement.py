import pygame
from pygame.constants import QUIT

pygame.init()
#add game windo
screen=pygame.display.set_mode((800,600))

##add title to the game window:
pygame.display.set_caption("Space invaders")

#add logo to the game window:
icon=pygame.image.load("python\Python Pygame\Logo.png")
pygame.display.set_icon(icon)

#add players
playerImg=pygame.image.load("python\Python Pygame\Logo2.png")

#coordinates of an image
playerx=370
playery=480

#function for drawing player on game window
def player(x,y):
    screen.blit(playerImg,(x,y))



#game loop
run=True
while run:
    #add color to the game window:
    screen.fill((0,0,0)) 
#movement of objects i game window:

    playery-=0.5 
    playerx+=0.5

#checking quit window condition:
    for event in pygame.event.get():
        if event.type==QUIT:
            run=False

#adding player(by calling function)
    player(playerx,playery)
#updating game window with colors added:
    pygame.display.update()
