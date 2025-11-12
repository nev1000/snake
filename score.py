import pygame

class Score(pygame.sprite.Sprite):

    def __init__(self, game):
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.font = pygame.font.SysFont(None, 34)
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.x = 575
        self.rect.y = 6
        self.score = 0
        self.prep_msg()

    def prep_msg(self):
        self.msg_img = self.font.render(str(self.score), True, (255, 255, 255), (0, 0, 0))
        self.msg_img_rect = self.msg_img.get_rect()
        self.msg_img_rect.center = self.rect.center
       
    def draw_button(self):
        pygame.draw.rect(self.screen, (0, 0, 0), self.rect, border_radius=12)
        self.screen.blit(self.msg_img, self.msg_img_rect)
