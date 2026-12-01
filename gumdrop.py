import pygame
import math

import pygame
import math
################## this is where i use gravity #####################
#youtube video reference https://www.youtube.com/watch?v=vAfveKX1pSc
class Gumdrop:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 5
        self.jump_s = -12
        self.gravity = 0.5
        self.velocity = 0
        self.on_ground = True
        self.jumps_left = 2

        self.image = pygame.image.load('gumdrop.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))

        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def move(self, keys, obstacles):

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            
#Obstacles through a donut
        for obstacle in obstacles:

            if self.rect.colliderect(obstacle):
                print("gumdrop hit a donut!")

          #STOP GUMDROP FROM MOVING THROUGH THE DONUT 
                if self.rect.centerx < obstacle.centerx:
                    self.rect.right = obstacle.left
                else:
                    self.rect.left = obstacle.right

    def jump(self):
        if self.jumps_left > 0:
            self.velocity = self.jump_s
            self.jumps_left -= 1
            self.on_ground = False
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self, ground, obstacles):

        self.rect.y += self.velocity
        self.velocity += self.gravity

  #GROUND SO THAT IT WONT GO THROUGH THE GROUNG 
        if self.rect.bottom >= ground:
            self.rect.bottom = ground
            self.velocity = 0
            self.on_ground = True
            self.jumps_left = 2

# DONUT COLLISIONS 
        for obstacle in obstacles:
            if not self.rect.colliderect(obstacle):
                continue
            #CHECK IF WORKING
            print("gummy hit a donut!")
            if self.velocity > 0:
                self.rect.bottom = obstacle.top
                self.velocity = 0
                self.on_ground = True
                self.jumps_left = 2
            
    def jump(self):
        if self.jumps_left > 0:
            self.velocity = self.jump_s
            self.jumps_left -= 1
            self.on_ground = False
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        
        
    