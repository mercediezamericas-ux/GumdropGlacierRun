import pygame
import random 
 
class Coin:
    def __init__ (self, width, height):
        self.image = pygame.image.load('coin.png').convert_alpha ()
        self.image = pygame.transform.scale(self.image, (40,40))
        
        self.width = width
        self.height = height
        self.rect = self.image.get_rect()
        
        self.spawn()
        
    def spawn (self):
        x = random.randint (150,480)
        y = random.randint (200,380)
        self.rect.topleft = (x,y)
        
        #pass in self and screen 
    def draw(self,screen):
        screen.blit(self.image, self.rect)
    
    def update():
        pass 