import pygame as pg
import sys
import random

def check_user():
    for event in pg.event.get():
        # If the user wants to exit, stop the game
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.KEYDOWN:
            check_keydown_events(event)
        elif event.type == pg.KEYUP:
            check_keyup_events(event)

def check_keydown_events(event):
    global player_2_speed, player_1_speed, paused, player_1_score, player_2_score
    
    if event.key == pg.K_UP:
        player_2_speed = -6
    if event.key == pg.K_DOWN:
        player_2_speed = 6
    if event.key == pg.K_w:
        player_1_speed = -6
    if event.key == pg.K_s:
        player_1_speed = 6
    if event.key == pg.K_RETURN:
        reset_ball()
        player_1_score = 0
        player_2_score = 0
    if event.key == pg.K_SPACE:
        if paused == False:
            paused = True
        else:
            paused = False 

def check_keyup_events(event):
    global player_2_speed, player_1_speed
    
    if event.key == pg.K_UP:
        player_2_speed = 0
    if event.key == pg.K_DOWN:
        player_2_speed = 0
    if event.key == pg.K_w:
        player_1_speed = 0
    if event.key == pg.K_s:
        player_1_speed = 0       

def update_screen():
    screen.fill("black")
    pg.draw.line(screen, "green",
                 screen_rect.midtop,
                 screen_rect.midbottom)

    pg.draw.ellipse(screen, "green", ball)

    pg.draw.rect(screen, "green", player_1)
    pg.draw.rect(screen, "green", player_2)

    player_1_score_img = score_font.render(str(player_1_score), True, "green")
    player_2_score_img = score_font.render(str(player_2_score), True, "green")

    screen.blit(player_1_score_img, (1/4*screen_rect.width, 20))
    screen.blit(player_2_score_img, (3/4*screen_rect.width, 20))

    if paused == True:
        show_message("paused")

    if player_1_score >= 5:
        show_message("player_1 won!")
    if player_2_score >= 5:
        show_message("player_2 won!")

    # Refreshes the screen. Everytime as the last instruction in update_screen()!
    pg.display.update()

def reset_ball():
    global ball_x_direction, ball_y_direction
    ball.centerx = screen_rect.centerx
    ball.y = random.randint(10, 500)

    ball_x_direction = random.choice([-1, 1])
    ball_y_direction = random.choice([-1, 1])

def point_won(player):
    global player_1_score, player_2_score
    if player == "player_1":
        player_1_score += 1
    else:
        player_2_score += 1

    reset_ball()

def update_ball_position():
    global ball_x_direction, ball_y_direction

    ball.x += ball_speed_x * ball_x_direction
    ball.y += ball_speed_y * ball_y_direction

    # Left and Right
    if ball.colliderect(player_1):
        ball_x_direction = 1
    if ball.colliderect(player_2):
        ball_x_direction = -1

    # Top and Bottom
    if ball.top <= screen_rect.top or ball.bottom >= screen_rect.bottom:
        ball_y_direction *= -1

    # Points
    if ball.right >= screen_rect.right:
        point_won("player_1")
    if ball.left <= screen_rect.left:
        point_won("player_2")

def update_player_1():
    player_1.y += player_1_speed

    if player_1.top < 0:
        player_1.top = 0
    if player_1.bottom > screen_rect.bottom:
        player_1.bottom = screen_rect.bottom

def update_player_2():
    player_2.y += player_2_speed

    if player_2.top < 0:
        player_2.top = 0
    if player_2.bottom > screen_rect.bottom:
        player_2.bottom = screen_rect.bottom    

def show_message(text):
    message_img = message_font.render(text, True, 'yellow', 'black')
    message_rect = message_img.get_rect()
    message_rect.center = screen_rect.center
    screen.blit(message_img, message_rect)

# Initialize the graphics
pg.init()

# Create the game screen
screen = pg.display.set_mode((800, 600))
pg.display.set_caption("Pong Game!")

# Create the grid(Rect object of the screen)
screen_rect = screen.get_rect()

# Clock settings
clock = pg.time.Clock()

# Ball settings
ball = pg.Rect(0,0, 30, 30)
ball.center = screen_rect.center
ball_speed_x = 6
ball_speed_y = 6
ball_x_direction = 1
ball_y_direction = 1

# Padels
player_1 = pg.Rect(0, 0, 15, 80)
player_1.midleft = screen_rect.midleft
player_2 = pg.Rect(0,0, 15,80)
player_2.midright = screen_rect.midright
player_1_speed = 0
player_2_speed = 0

# Scoring System
player_1_score = 0
player_2_score = 0
score_font = pg.font.Font(None, 80)

paused = False
message_font = pg.font.Font(None, 50)

# Event Loop
while True:
    check_user()
    if paused == False and player_1_score < 5 and player_2_score < 5:
        update_ball_position()
        update_player_1()
        update_player_2()
    update_screen()
    clock.tick(60)