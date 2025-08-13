import pygame
import os
pygame.init()
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption("Space Invaders Game")
background = pygame.image.load("Space Invaders/background.png")
ship1 = pygame.image.load("Space Invaders/RED SPACESHIP.png")
ship2 = pygame.image.load("Space Invaders/YELLOW SPACESHIP.png") 
redship = pygame.transform.rotate(pygame.transform.scale(ship1,(60,40)),90)
yellowship = pygame.transform.rotate(pygame.transform.scale(ship2,(60,40)),270)
bulletvelocity = 7
fps = 60
velocity = 2
def drawindow(red,yellow,redbullet,yellowbullet):
    screen.blit(background,(0,0))
    screen.blit(redship,(red.x,red.y))
    screen.blit(yellowship,(yellow.x,yellow.y))
    for i in redbullet:
       pygame.draw.rect(screen,"red",i )
    for i in yellowbullet:
       pygame.draw.rect(screen,"yellow",i )
    pygame.display.update()

def redshipmovement(keypress,red):
   if keypress[pygame.K_a]:
      red.x-= velocity 
   if keypress[pygame.K_w]:
      red.y-= velocity 
   if keypress[pygame.K_s]:
      red.y+= velocity 
   if keypress[pygame.K_d]:
      red.x+= velocity 
  
      
def yellowshipmovement(keypress,red):
    if keypress[pygame.K_LEFT]:
      red.x-= velocity 
    if keypress[pygame.K_UP]:
      red.y-= velocity 
    if keypress[pygame.K_DOWN]:
      red.y+= velocity 
    if keypress[pygame.K_RIGHT]:
      red.x+= velocity

def handlebullets(red,yellow,redbullet,yellowbullet):
   for i in yellowbullet:
      i.x-=bulletvelocity
      if red.colliderect(i):
         screen.blit("red ship got hit",(900,500))
         pygame.display.update()

   for i in redbullet:
      i.x+=bulletvelocity
      if yellow.colliderect(i):
         screen.blit("yellow ship got hit",(900,500))
         pygame.display.update()



   
   
   
   






def main():
    run = True
    red = pygame.Rect(250,250,60,40)
    yellow = pygame.Rect(700,250,60,40)
    yellowbullet = []
    redbullet = []

    while run:
        pygame.display.update()
        for i in pygame.event.get():
            if i.type == pygame.KEYDOWN:
               if i.key == pygame.K_LSHIFT:
                  bullet = pygame.Rect(red.x+red.width,red.y+red.height//2-2,20,10)
                  redbullet.append(bullet)
               if i.key == pygame.K_RSHIFT:
                  bullet = pygame.Rect(yellow.x+yellow.width,yellow.y+yellow.height//2-2,20,10)
                  yellowbullet.append(bullet)
               
   

         
            if i.type == pygame.QUIT:
             run = False
        keypress = pygame.key.get_pressed()
        redshipmovement(keypress,red)
        yellowshipmovement(keypress,yellow)
        handlebullets(red,yellow,redbullet,yellowbullet)
        drawindow(red,yellow,redbullet,yellowbullet)
        pygame.display.update()
main()





































