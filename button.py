import pygame

class Button(pygame.sprite.Sprite):

    def __init__(self, game, msg="PLAY"):
        pygame.sprite.Sprite.__init__(self)
        self.msg = msg
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.font = pygame.font.SysFont(None, 48)
        self.rect = pygame.Rect(0, 0, 100, 50)
        self.rect.center = self.screen_rect.center
        self.prep_msg(msg)

    def prep_msg(self, msg):
        self.msg_img = self.font.render(msg, True, (0, 0, 0), (0, 220, 0))
        self.msg_img_rect = self.msg_img.get_rect()
        self.msg_img_rect.center = self.rect.center
    
    def draw_button(self):
        pygame.draw.rect(self.screen, (0, 220, 0), self.rect, border_radius=12)
        self.screen.blit(self.msg_img, self.msg_img_rect)