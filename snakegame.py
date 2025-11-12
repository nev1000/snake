import pygame
import pygame_gui
import sys
from grid import Block
from snake import Snake
from apple import Apple
from button import Button
from score import Score
from message import Block1
import sqlite3


WIDTH = 600
HEIGHT = 400

def initialize_database():
    connection = sqlite3.connect('scorey.db')
    cursor = connection.cursor()

    command1 = """CREATE TABLE IF NOT EXISTS player (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
                )
    """
    command2 = """CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL,
                player INTEGER,
                FOREIGN KEY (player) REFERENCES player(id))
    """

    cursor.execute(command1)
    cursor.execute(command2)
    connection.commit()
    connection.close()


class SnakeGame:
    def __init__(self):
       
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT))
        self.snake = Snake(self)
        self.apple = Apple(self)
        self.snake_direction = None
        self.clock = pygame.time.Clock()  
        self.button = Button(self)
        self.game_active = False
        self.scorey = Score(self)
        self.game_over = False
        self.g_message = Block1(self)
        self.county = 0

    def run_game(self):
        clock = pygame.time.Clock()
        pygame.init()
        count = 0
        while True:   
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    self.check_keydown_events(event, count)

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    self.check_play_button(mouse_pos)

            self.screen.fill((0, 0, 0))
            self.draw_grid()
            if self.game_active:
                self.check_self_collision()
                self.check_collision()
                if self.game_over:
                    break
                self.draw_apple()
                self.snake.update(count)
                self.snake.draw()
                self.check_wall_collision()
                self.scorey.draw_button()
            else:
                self.button.draw_button()
            pygame.display.flip()
            self.clock.tick(10) 
        
        self.game_over_sequence(clock)
    
    def game_over_sequence(self, clock):
        self.county = 0
        manager = pygame_gui.UIManager((600, 400))
        text_entry = pygame_gui.elements.UITextEntryLine(
        relative_rect=pygame.Rect((200, 150), (200, 50)),
        manager=manager
        )

        label = pygame_gui.elements.UILabel(
        relative_rect=pygame.Rect((200, 100), (200, 40)),  # position and size
        text='Enter your name',
        manager=manager
        )

        submit_button = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((250, 220), (100, 40)),
        text='Submit',
        manager=manager
        )

        submitted = False
        user_text = ""

        while not submitted:
            time_delta = clock.tick(60) / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                if event.type == pygame.USEREVENT:
                    if event.user_type == pygame_gui.UI_BUTTON_PRESSED:
                        if event.ui_element == submit_button:
                            user_text = text_entry.get_text()
                            print("You entered:", user_text)
                            submitted = True
                            self.insert_into_db(user_text)
                            
                manager.process_events(event)

            self.screen.fill((0, 0, 0))
            self.county += 1

            if self.county < 60:  # 60 ticks = ~6 seconds at 10 FPS
                self.g_message.prep_msg("GAME OVER")
                self.g_message.draw_message()
            elif self.county < 120:
                self.g_message.prep_msg(f"YOU SCORED {self.scorey.score}")
                self.g_message.draw_message()
            else:
                manager.update(time_delta)
                manager.draw_ui(self.screen)

            pygame.display.flip()

    def insert_into_db(self, name):
         connection = sqlite3.connect('scorey.db')
         cursor = connection.cursor()
        
         
         cursor.execute("SELECT * FROM player")
         all_players = cursor.fetchall()
         print(all_players)  


         cursor.execute("INSERT INTO player (name) VALUES (?)", (name,))

         cursor.execute("SELECT id FROM player WHERE name = ?", (name,))
         result = cursor.fetchone()
         command2 = "INSERT INTO PLAYER (name) VALUES (?)"
         cursor.execute(command2, (result))


         connection.commit()
         connection.close()

    def check_play_button(self, mouse_pos):
        if self.button.rect.collidepoint(mouse_pos):
            self.game_active = True

    def check_keydown_events(self, event, count):
        if event.key == pygame.K_q:
            sys.exit()
        self.snake.stop()
        if event.key == pygame.K_LEFT and not self.snake.moving_right:
           self.snake.moving_left = True

        elif event.key == pygame.K_RIGHT and not self.snake.moving_left:
           self.snake.moving_right = True

        elif event.key == pygame.K_UP and not self.snake.moving_down:
           self.snake.moving_up = True

        elif event.key == pygame.K_DOWN and not self.snake.moving_up:
           self.snake.moving_down = True
        
    
    def check_self_collision(self):
        head_pos = self.snake.position[-1]
        image = pygame.Surface([24,24])
        recty = image.get_rect()
        recty.x = head_pos[0]
        recty.y = head_pos[1]

        for tup in self.snake.position[:-1]:
            image = pygame.Surface([24, 24])
            recty1 = image.get_rect()
            recty1.x = tup[0]
            recty1.y = tup[1]
            if recty.colliderect(recty1):
             
                self.game_active = False
                self.game_over = True

    def draw_apple(self):
        self.apple.draw()
    
    def check_wall_collision(self):
        for i in range(len(self.snake.position) - 1, -1, -1):
            if (self.snake.position[i][0] < - 24):
                self.snake.position[i] = (WIDTH, self.snake.position[i][1])
                break

            elif (self.snake.position[i][0] > WIDTH + 24):
                self.snake.position[i] = (0, self.snake.position[i][1])

            elif (self.snake.position[i][1] < - 24):
                self.snake.position[i] = (self.snake.position[i][0], HEIGHT)
                break

            elif (self.snake.position[i][1] > HEIGHT + 24):
                self.snake.position[i] = (self.snake.position[i][0], 0)

    def check_collision(self):
        head_pos = self.snake.position[-1]
        image = pygame.Surface([24,24])
        recty = image.get_rect()
        recty.x = head_pos[0]
        recty.y = head_pos[1]

        if recty.colliderect(self.apple.rect):
            self.snake.eat_apple(self.apple.rect)
            self.scorey.score += 1
            self.scorey.prep_msg()
            self.apple.move()
    
    def draw_grid(self):
        green = (0, 132, 0)
        for y in range(0, HEIGHT, 50):
            for x in range(0,WIDTH):
                pygame.draw.rect(self.screen, (0, 0, 0), pygame.Rect(x, y, 50, 50),  1)
                
initialize_database()
sg = SnakeGame()
sg.run_game()