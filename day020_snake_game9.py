from copy import deepcopy as dp
import random as rm
from turtle import Turtle, Screen
import colorgram as clg
import math
import os
import time as t
import func.func020_1 as mfu




os.system("cls")

X_SCREEN_LIMIT = 600
Y_SCREEN_LIMIT = 600
DOT_SIZE = 20
SNAKE_LENGTH = 3
Logs = mfu.ManageLogs()

SNAKE = mfu.Snake(X_SCREEN_LIMIT, Y_SCREEN_LIMIT, DOT_SIZE, SNAKE_LENGTH)

SCOREBOARD = mfu.Scoreboard(X_SCREEN_LIMIT, Y_SCREEN_LIMIT)

FOOD = mfu.Food(DOT_SIZE)

SCREEN = Screen()
SCREEN.setup(height = X_SCREEN_LIMIT, width = X_SCREEN_LIMIT)
SCREEN.tracer(0)
SCREEN.bgcolor("black")
SCREEN.listen()


TOP = 10
CONTINUE_GAME = True
SCREEN.listen()

while CONTINUE_GAME:
    PLAYER_NAME = SCREEN.textinput("Player name", "Enter player name")
    print(PLAYER_NAME)
    SNAKE.update_continue_moving()
    SCREEN.listen()
    while SNAKE.continue_moving:
        SNAKE.move_snake_body()
        SCREEN.onkeypress(SNAKE.update_snake_turn_left, 'a')
        SCREEN.onkeypress(SNAKE.update_snake_turn_right, 'd')
        SNAKE.move_snake_head()
        if SNAKE.check_snake_outside_screen() or SNAKE.check_snake_eat_tale():
            Logs.update_top10_list_players(PLAYER_NAME, SCOREBOARD.read_score(), TOP)
            Logs.update_log_file(PLAYER_NAME, SCOREBOARD.read_score())
            SNAKE.update_reset_snake()
            SCOREBOARD.update_reset_score()
        elif SNAKE.check_snake_eat_dot(FOOD.coord[0], FOOD.coord[1]):
            SNAKE.update_snake_increase()
            FOOD.create_snake_food()
            SCOREBOARD.update_snake_score()
        t.sleep(0.2)
        SCREEN.update()

SCREEN.exitonclick()
