import pygame

class Settings:
    def __init__(self):
        self.gumdrop_speed= 1.5
        self.baddrop_speed = 1 

    
def init(self):
    pygame.init()
    self.settings = Settings()
    
    self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
    self.settings.screen_width = self.screen.get_rect().width
    self.settings.screen_height = self.screen.get_rect().height
