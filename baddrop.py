import pygame
#####using gravty here
class Baddrop:
    def __init__(self, x, y):
        self.gravity = .5
        self.y_speed = 0
        self.speed =.5

        self.image = pygame.image.load('baddrop.png').convert_alpha()

        self.image = pygame.transform.scale(self.image, (80,80))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def update(self, gumdrop):
        # follow the good drop guy 
        if self.rect.x < gumdrop.rect.x:
            self.rect.x += self.speed
        elif self.rect.x > gumdrop.rect.x:
            self.rect.x -= self.speed
            
       #
            #THIS FOLLOWS HIM HORIZONATALLY S
        if self.rect.y < gumdrop.rect.y:
           self.rect.y += self.speed
        elif self.rect.y >gumdrop.rect.y:
            self.rect.y -= self.speed
            
            
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)