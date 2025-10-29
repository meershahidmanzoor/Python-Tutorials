from numpy import *
import pygame
from math import *
from pygame import mixer
pygame.init()
from pygame.constants import K_DOWN, K_LEFT, K_RIGHT, K_SPACE, QUIT
#game window
screen=pygame.display.set_mode((800,600))
#window name
pygame.display.set_caption("Shahid Manzoor")
#window icon
icon=pygame.image.load("python\Python Pygame\Alien.png")
pygame.display.set_icon(icon)
#window baclground
bg=pygame.image.load("python\Python Pygame\Bg.png")
#background music throughout game
mixer.music.load("python\Python Pygame\Background.wav")
mixer.music.play(-1)
#player image
playerimg=pygame.image.load("python\Python Pygame\Logo2.png")
x=370
y=480
xinc=0
#enemy list
eimg=[]
ex=[]
ey=[]
exinc=[]
eyinc=[]
num=5
for i in range(num):
    eimg.append(pygame.image.load("python\Python Pygame\enemy.png"))
    ex.append(random.randint(0,735))
    ey.append(random.randint(50,100))
    exinc.append(5)
    eyinc.append(0)
#enemy function:
def enemy(x,y,i):
    screen.blit(eimg[i],(x,y))
bullet=pygame.image.load("python\Python Pygame\Bullet.png")
bx=0
by=480
bxinc=0
byinc=40
#bullet fire function
bulletsate="ready"
def firebullet(x,y):
    global bulletsate
    bulletsate="fire"
    screen.blit(bullet,(x+16,y+10))
#collision function
def collision(bx,by,ex,ey):
    dist=sqrt(power((ex-bx),2)+pow((ey-by),2))
    if dist<27:
        return True
    else:
        return False

score_val=0
score_f=pygame.font.Font("freesansbold.ttf",32)
sx=10
sy=10
#score function
def showscore(x,y):
    score=score_f.render("score:"+str(score_val),True,(255,255,255))
    screen.blit(score,(x,y))

text_f=pygame.font.Font("freesansbold.ttf",64)

#game over function
def gameover(x,y):
    text=text_f.render("Game Over",True,(255,255,255))
    screen.blit(text,(x,y))
run=True
#game loop control
while run:

    #bg image add
    screen.blit(bg,(0,0))

    #exit condition
    for event in pygame.event.get():
        if event.type==QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==K_LEFT:
                xinc=-10
            if event.key==K_RIGHT:
                xinc=10   
            if event.key==K_SPACE:
                if bulletsate=="ready":
                   bullet_sound= mixer.Sound("python\Python Pygame\laser.wav")
                   bullet_sound.play()
                   bx=x
                   firebullet(bx,by)
        if event.type==pygame.KEYUP:
            if event.key==K_LEFT:
                xinc=0
            if event.key==K_RIGHT:
                xinc=0  

#enemies movements(num)       
    for i in range(num):
        ex[i]=ex[i]+exinc[i]
#enemy boundary conditions
        if ex[i]<=0:
          exinc[i]=4
          ey[i]=ey[i]+40
        if ex[i]>=735:
          exinc[i]=-4
          ey[i]=ey[i]+40
        enemy(ex[i],ey[i],i)

#collision condition
        coll=collision(ex[i],bx,ey[i],by)
        if coll:
          explosion_sound=mixer.Sound("python\Python Pygame\laser.wav")
          explosion_sound.play()
          by=480
          bulletsate="ready"
          score_val+=1
          ex[i]=random.randint(0,736)
          ey[i]=random.randint(50,150)
#game over condition:
        if ey[i]>480:
            for j in range(num):
                ey[j]=2000
            gameover(250,250)
            break

#boundary condition for player
    if x<=0 :
        xinc=5
    if x>=735:
        xinc=-5
    x=x+xinc

#continue movement of bullet upto y=0   
    if bulletsate=="fire":
        firebullet(bx,by)
        by=by-byinc
#boundary condition for bullet
    if by<=0:
        bulletsate="ready"
        by=480
    
    screen.blit(playerimg,(x,y))
    showscore(sx,sy)
    pygame.display.update()