import pygame
import sys

class Block(pygame.sprite.Sprite):

    def __init__(self, game):
        
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface([30, 30])
        self.screen = game.screen

       # Fetch the rectangle object that has the dimensions of the image
       # Update the position of this object by setting the values of rect.x and rect.y
        self.rect = self.image.get_rect()

    
    def draw(self):

        pygame.draw.rect(self.screen, (0, 0, 0), pygame.Rect(30, 30, 60, 60),  2)


