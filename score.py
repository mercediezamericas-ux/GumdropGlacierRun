import pygame
#ok now that the score in in, i want to make it add one so i need an empty list 
class Score:
    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font('OFL.ttf',size = 36)
                

    def add_point(self):
        self.score += 1
        print('score:', self.score)
        
##draw and blit
    def draw(self, screen):
        score_text = self.font.render(f"the score: {self.score}", True, (255, 0, 0))
        screen.blit(score_text, (250, 10))
        
        #collect 10 that way we can enter the final boss round 