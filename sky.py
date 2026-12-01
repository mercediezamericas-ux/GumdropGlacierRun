
import pygame
import random

TS = 16
scale = 4
scale2 = 3

WIDTH = 10 * TS * scale
HEIGHT = 10 * TS * scale

class Infinitesky:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        image = pygame.image.load('candy.png').convert_alpha()
        self.obstacle_img = image.subsurface((263, 0, 17, 17))
        self.obstacle_img = pygame.transform.scale(self.obstacle_img, (64, 64))

        self.obstacles = []
        self.spawn_timer = 0
        self.spawn_delay = 1500
        self.speed = 5

    #spawn da things 
    def spawn_obstacle(self):
        y = random.randint(100,400)

        obstacle = pygame.Rect(self.width, y, 64, 64)
        self.obstacles.append(obstacle)

    def update(self, dt):

        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_delay:
            self.spawn_obstacle()
            self.spawn_timer = 0
        for obstacle in self.obstacles:
            obstacle.x -= self.speed
        #need to make a new list for this so that obstables know what to do
            
            #this list comphension just makes it so that obstacles will move entirely off the screen 
        new_obstacles = []

        for obstacle in self.obstacles:
            if obstacle.right > 0:
                new_obstacles.append(obstacle)

        self.obstacles = new_obstacles

    def draw(self, screen):
        for obstacle in self.obstacles:
            screen.blit(self.obstacle_img, obstacle)