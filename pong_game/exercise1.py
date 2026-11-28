import pygame as pg
import sys

def check_user():
    for event in pg.event.get():
        # If the user wants to exit, stop the game
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

def update_screen():
    pg.draw.line(screen, "green",
                 screen_rect.midtop,
                 screen_rect.midbottom)

    pg.draw.line(screen, "red", (10, 50), (790, 50))
    pg.draw.circle(screen, "white", screen_rect.center, 30)
    pg.draw.rect(screen, "white", )

    # Refreshes the screen. Everytime as the last instruction in update_screen()!
    pg.display.update()

# Initialize the graphics
pg.init()

# Create the game screen
screen = pg.display.set_mode((800, 600))
pg.display.set_caption("Pong Game!")

# Create the grid(Rect object of the screen)
screen_rect = screen.get_rect()

# Clock settings
clock = pg.time.Clock()

# Event Loop
while True:
    check_user()
    update_screen()
    clock.tick(60)