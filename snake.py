import pygame

class Snake(pygame.sprite.Sprite):

    def __init__(self, game):
        pygame.sprite.Sprite.__init__(self)
        self.screen = game.screen
        self.moving_down = False
        self.moving_up = False
        self.moving_left = False
        self.moving_right = False
        self.current_direction = None
        self.speed = 25
        self.position = [(0,0)]
        self.just_eaten = False
        self.cool_listy_dicty = [] 
        self.special_index = None
    
    def update(self, count):
        
        if self.just_eaten:
            self.special_index -= 2
            if self.special_index == -1:
                self.just_eaten = False
        if self.moving_down:
            self.position.append((self.position[-1][0], self.position[-1][1] + self.speed))
            self.position.pop(0)
        elif self.moving_up:
            self.position.append((self.position[-1][0], self.position[-1][1] - self.speed))
            self.position.pop(0)
        elif self.moving_left:
            self.position.append((self.position[-1][0] - self.speed, self.position[-1][1]))
            self.position.pop(0)
        elif self.moving_right:
            self.position.append((self.position[-1][0] + self.speed, self.position[-1][1]))
            self.position.pop(0)
        
    def eat_apple(self, rect):
        new_pos = (rect.x, rect.y)
        self.position.append(new_pos)
        self.just_eaten = True
        self.special_index = len(self.position)-1
        
    def stop(self):
        self.moving_left = False
        self.moving_right = False
        self.moving_up = False
        self.moving_down = False
    
    def draw(self):               
        for i in range(len(self.position) - 1, -1, -1):
            if i == self.special_index:
                 pygame.draw.circle(self.screen, (0, 120, 0), (self.position[i][0] + 12, self.position[i][1]+ 12), 18)
            else:
                 pygame.draw.rect(self.screen, (0, 120, 0), pygame.Rect(self.position[i][0], self.position[i][1], 24, 24),  0)
        
    def simple_eat(self):
        if self.moving_down:
            self.position.insert(0, (self.position[0][0], self.position[0][1] - (self.speed)))

        elif self.moving_up:
            self.position.insert(0,(self.position[0][0], self.position[0][1] + self.speed))

        elif self.moving_left:
            self.position.insert(0, (self.position[0][0] + self.speed, self.position[0][1]))

        elif self.moving_right:
            self.position.insert(0, (self.position[0][0] - self.speed, self.position[0][1]))