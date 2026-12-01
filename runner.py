#imports
import pygame
import random

TS = 16
scale = 4
scale2 = 3
WIDTH = 10*TS*scale
HEIGHT = 10*TS*scale 
clock = pygame.time.Clock()

image = pygame.image.load('candy.png')
obstacle_image = image.subsurface((9* 17, 0*17 , TS,TS))
#HMMM I CHAGED THIS BUT IT ONLY DOES SOME 
obstacle_image = pygame.transform.scale(obstacle_image, (80,80))

class Infiniteground:

    def __init__(self, width, ground_y):
        self.width = width
        self.ground_y = ground_y
        self.obstacles = []
        self.spawn_timer = 0
        self.spawn_delay = 1500
        self.speed = 5

    def spawn_obstacle(self):

        height = random.randint(40, 70)
        obstacle_width = 35
        obstacle = pygame.Rect(self.width, self.ground_y - height, obstacle_width, height)
        self.obstacles.append(obstacle)
        
    def update(self, dt):
        #true but now i need to add an obstacle 

        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_delay:
            self.spawn_obstacle()
            self.spawn_timer = 0
        for obstacle in self.obstacles:
            obstacle.x -= self.speed

      ## the the obstacles off the screen once they pass so that it does not break 
        for obstacle in self.obstacles:
            if obstacle.right <= 0:
                self.obstacles.remove(obstacle)
            #lesson learned: you can have a for statement and if statement however
            #beacuase its a if statement you can run it either way it just goes line by line and checks and then uses the if like a filter
    
        
    def draw(self, screen):
        for obstacle in self.obstacles:
            img = pygame.transform.scale(obstacle_image, (obstacle.width, obstacle.height))
            screen.blit(img, obstacle)
