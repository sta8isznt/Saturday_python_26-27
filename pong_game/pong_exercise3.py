import pygame as pg
import sys
import random

def check_user():
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.KEYDOWN:
            check_keydown_events(event)
        elif event.type == pg.KEYUP:
            check_keyup_events(event)

def update_screen():
    screen.fill('black')

    pg.draw.aaline(screen, 'white', screen_rect.midtop, screen_rect.midbottom)
    pg.draw.ellipse(screen, 'white', ball)

    pg.draw.rect(screen, 'white', player_1)
    pg.draw.rect(screen, 'white', player_2)

    if paused:
        show_message("ΠΑΥΣΗ")
    else:
        update_ball_position()
        update_player_1_pos()
        update_player_2_pos()
    update_score()
    pg.display.update()

def check_keydown_events(event):
    global player_1_speed, player_2_speed, paused
    if event.key == pg.K_SPACE:
        paused = not paused
    if event.key == pg.K_UP:
        player_2_speed = -6
    if event.key == pg.K_DOWN:
        player_2_speed = 6
    if event.key == pg.K_w:
        player_1_speed = -6
    if event.key == pg.K_s:
        player_1_speed = 6

def check_keyup_events(event):
    global player_1_speed, player_2_speed
    if event.key == pg.K_UP:
        player_2_speed = 0
    if event.key == pg.K_DOWN:
        player_2_speed = 0
    if event.key == pg.K_w:
        player_1_speed = 0
    if event.key == pg.K_s:
        player_1_speed = 0

def update_ball_position():
    global ball_x_direction, ball_y_direction
    ball.x += ball_speed_x * ball_x_direction
    ball.y += ball_speed_y * ball_y_direction

    # Τοίχοι πάνω και κάτω
    if ball.bottom >= screen_rect.bottom or ball.top <= 0:
        ball_y_direction *= -1

    # Paddles
    if ball.colliderect(player_1):
        ball_x_direction = 1
    if ball.colliderect(player_2):
        ball_x_direction = -1

    # Πόντοι
    if ball.right >= screen_rect.right:
        point_won("player_1")
    if ball.left <= 0:
        point_won("player_2")

def update_player_1_pos():
    player_1.y += player_1_speed
    if player_1.top < 0:
        player_1.top = 0
    elif player_1.bottom > screen_rect.bottom:
        player_1.bottom = screen_rect.bottom

def update_player_2_pos():
    player_2.y += player_2_speed
    if player_2.top < 0:
        player_2.top = 0
    elif player_2.bottom > screen_rect.bottom:
        player_2.bottom = screen_rect.bottom

def point_won(winner):
    global player_1_score, player_2_score
    if winner == "player_1":
        player_1_score += 1
    elif winner == "player_2":
        player_2_score += 1

    reset_ball()

def reset_ball():
    global ball_x_direction, ball_y_direction
    ball.centerx = screen_rect.centerx
    ball.y = random.randint(10, 100)
    ball_x_direction = random.choice([-1, 1])
    ball_y_direction = random.choice([-1, 1])

def update_score():
    player_1_img = score_font.render(str(player_1_score), True, 'white', 'black')
    player_2_img = score_font.render(str(player_2_score), True, 'white', 'black')

    screen.blit(player_1_img, (screen_rect.width / 4, 20))
    screen.blit(player_2_img, (screen_rect.width / 4 * 3, 20))

def show_message(text):
    message_img = message_font.render(text, True, 'yellow', 'black')
    message_rect = message_img.get_rect()
    message_rect.center = screen_rect.center
    screen.blit(message_img, message_rect)

# Initialize the graphics
pg.init()

# Create the game screen
screen = pg.display.set_mode((600, 600))
pg.display.set_caption("Pong Game")
screen_rect = screen.get_rect()

# Ball
ball = pg.Rect(0, 0, 30, 30)
ball.center = screen_rect.center
ball_speed_x = 6
ball_speed_y = 6
ball_x_direction = 1
ball_y_direction = 1

# Paddles
player_1 = pg.Rect(0, 0, 20, 100)
player_1.midleft = screen_rect.midleft
player_2 = pg.Rect(0, 0, 20, 100)
player_2.midright = screen_rect.midright
player_1_speed = 0
player_2_speed = 0

# Scoring
player_1_score = 0
player_2_score = 0
score_font = pg.font.Font(None, 80)

# Pause
paused = False
message_font = pg.font.Font(None, 50)

# Clock settings
clock = pg.time.Clock()

# Event Loop
while True:
    check_user()
    update_screen()
    clock.tick(60)
