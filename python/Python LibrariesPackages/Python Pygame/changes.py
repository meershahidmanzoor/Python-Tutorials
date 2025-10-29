import pygame
from pygame.constants import QUIT
pygame.init()
screen=pygame.display.set_mode((800,600))

##add title to the game window:
pygame.display.set_caption("Space invaders")

#add logo to the game window:
icon=pygame.image.load("python\Python Pygame\Logo.png")
pygame.display.set_icon(icon)
run=True
while run:
    for event in pygame.event.get():
        if event.type==QUIT:
            run=False
#add color to the game window:
    screen.fill((0,0,0))  
#updating game window with colors added:
    pygame.display.update()
