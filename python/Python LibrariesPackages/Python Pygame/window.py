from pygame import *
import pygame

#initialise pygame:->
pygame.init()

#create game window(screen):->
display=pygame.display.set_mode((800,600))

#set window title
pygame.display.set_caption("Snake game")

#Game loop:
running=True
while running:
    for event in pygame.event.get():#checking all events
        if event.type==pygame.QUIT:
            running=False
   


         
    