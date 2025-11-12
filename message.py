import pygame

class Block1(pygame.sprite.Sprite):

    def __init__(self, game):
        pygame.sprite.Sprite.__init__(self)
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.font = pygame.font.SysFont(None, 48)
        self.rect = pygame.Rect(0, 0, 100, 50)
        self.rect.center = self.screen_rect.center
    
    
    def prep_msg(self, msg):
        self.msg_img = self.font.render(msg, True, (255, 255, 255), (0, 0, 0))
        self.msg_img_rect = self.msg_img.get_rect()
        self.msg_img_rect.center = self.rect.center
    
    def draw_message(self):
        self.screen.blit(self.msg_img, self.msg_img_rect)
    