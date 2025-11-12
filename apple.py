import pygame
import random
from random import randint


class Apple(pygame.sprite.Sprite):

    def __init__(self, game):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface([24, 24])
        self.image.fill((200, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = 300
        self.rect.y = 200
        self.screen = game.screen

    def move(self):
        x_values = [x for x in range(0, 550, 25)]
        y_values = [x for x in range(0, 400, 25)]
        self.rect.x = random.choice(x_values)
        self.rect.y = random.choice(y_values)

    def draw(self):
        #self.screen.blit(self.image, self.rect)
        pygame.draw.circle(self.screen, (255, 0, 0), (self.rect.x + 12, self.rect.y + 12), 12)