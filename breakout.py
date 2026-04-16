import pgzrun
import pygame
from random import randint

from pgzero.builtins import *
import pgzero.screen

screen: pgzero.screen.Screen

# from pgzero.actor import Actor
# from pgzero import screen

# added
# ---------**------------*-----------
# bricks layout change everygame - rnd colour OK
# background img OK
# changed icons OK
# updates + shows lives OK
# size of img NOTOK
# clean code OK
# game over screen OK
# lives 0 => game stopt OK
# option to play again OK
# sound added (when life lost) OK

WIDTH = 800
HEIGHT = 600
center = [200, 200]

all_bricks = []
all_lifes = []

background = Actor("space_pic.webp")
game_over_background = Actor("game_over")

player = Actor("yellow_square")
player.pos = [WIDTH - 200, HEIGHT - 50]

character = Actor("pink_character.png")
character.pos = [650, 450]
character_speed = [3, -3]


start_game_btn = Actor("frog_idle")
start_game_btn.pos = [300, 350]


def random_even_number():
    while True:
        n = randint(1, 18)
        if n % 2 != 0:
            return n


# returns random brick color
def brick_color():
    rnd_nr = random_even_number()
    bt = "-breakout-tiles"
    if rnd_nr < 10:
        tile = f"0{rnd_nr}{bt}"
    else:
        tile = f"{rnd_nr}{bt}"
    return tile


def make_all_bricks():
    # all_bricks - position
    for y in range(0, 7 * 30, 30):
        for x in range(0, WIDTH, 100):
            brick_colors = brick_color()
            brick = Actor(brick_colors, anchor=["left", "top"])
            brick.pos = [x, y]
            all_bricks.append(brick)


make_all_bricks()


def draw():
    screen.clear()

    if len(all_lifes) > 0:
        background.draw()
        # print(1)
        for brick in all_bricks:
            brick.draw()
        for life in all_lifes:
            life.draw()
        player.draw()
        character.draw()
    if len(all_lifes) <= 0:
        # print(3)
        game_over_background.draw()
        start_game_btn.draw()
    if len(all_lifes) <= 0 and len(all_bricks) == 0:
        background.draw()
        start_game_btn.draw()


def invert_horizontal_speed():
    character_speed[0] *= -1


def invert_vertical_speed():
    character_speed[1] *= -1


def new_lifes():
    for _ in range(3):
        all_lifes.append(Actor("full_heart.png"))

    # all_lifes position/spacing hearts
    y_pos_lifes = 10
    for life in all_lifes:
        y_pos_lifes += 25
        life.pos = [y_pos_lifes, HEIGHT - 35]


new_lifes()


def update():
    if len(all_lifes) > 0:
        # center[0] += 1

        # character moving around
        character.x += character_speed[0]
        character.y += character_speed[1]

        if character.right > WIDTH or character.left < 0:
            invert_horizontal_speed()
        if character.top < 0 or character.colliderect(player):
            invert_vertical_speed()
        if character.bottom > HEIGHT:
            all_lifes.pop(-1)
            sounds.eep.play()
            invert_vertical_speed()

        # delete knocked brick
        to_delete = []
        for brick in all_bricks:
            if character.colliderect(brick):
                to_delete.append(brick)
                invert_vertical_speed()

        for brick in to_delete:
            all_bricks.remove(brick)


# mouse moves = player moves (horizontally)
def on_mouse_move(pos):
    player.x = pos[0]


# restart game
def on_mouse_down(pos, button):
    if button == mouse.LEFT and start_game_btn.collidepoint(pos):
        print("start game btn selected")
    # reset values
    new_lifes()
    make_all_bricks()
    draw()


pgzrun.go()
