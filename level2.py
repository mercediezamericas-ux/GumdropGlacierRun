import pygame
import random
import baddrop

class Boss:

    def __init__(self, baddrop, width, height):

        self.baddrop = baddrop

        self.speed = 5
        self.dx = 5
        self.dy = 0

        self.timer = 0
        self.change_time = 1000

        self.hits = 0
        self.baddrop.rect.center = (width - 200, height // 2)

    def update(self, dt, width, height):
        self.timer += dt
        if self.timer >= self.change_time:
            self.dx = random.randint(-self.speed, self.speed)
            self.dy = random.randint(-self.speed, self.speed)
            self.timer = 0
        self.baddrop.rect.x += self.dx
        self.baddrop.rect.y += self.dy

        self.baddrop.rect.clamp_ip(pygame.Rect(0, 0, width, height))

    def check_click(self, mouse_position):

        if self.baddrop.rect.collidepoint(mouse_position):

            self.hits += 1
            print("Boss hit:", self.hits)
            return True
        return False
    def draw(self, screen):
        self.baddrop.draw(screen)
