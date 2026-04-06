"""MAIN PROGRAM FOR TURTLE RACES"""

from copy import deepcopy as dp
import random as rm
from turtle import Turtle, Screen
import colorgram as clg
import func.func019_2 as mfu
import func.var019 as mv
import math
import os

os.system("cls")

DICT_TURTLES = mfu.classes_create()


SCREEN = Screen()
SCREEN.colormode(255)
# SCREEN.setup(width = 500, height = 500)


X_INITIAL_START = - 490
Y_INITIAL_START = 300
X_FINISH = 450
X_START = X_INITIAL_START
Y_START = Y_INITIAL_START
for key, value in DICT_TURTLES.items():
    value.penup()
    if key == len(DICT_TURTLES):
        value.setposition(X_FINISH, Y_START * (-1))
        value.pendown()
        value.setheading(90)
        value.speed(5)
        position = 0
        pos = ()
        while position <= Y_INITIAL_START:
            value.forward(5)
            pos = value.position()
            position = pos[1]
        value.setheading(200)
        value.speed(5)
        value.penup()
    value.setposition(X_START, Y_START)
    value.setheading(0)
    Y_START -= 40
    name = rm.choice(mfu.LIST_NAMES_COPY)
    mfu.LIST_NAMES_COPY.pop(mfu.LIST_NAMES_COPY.index(name))
    color = value.color()
    value.write(f"{name} ({str(color[0])})", font=('Arial', 10,'bold'))

user_bet = SCREEN.textinput("Make your bet", "Write name of a player.")

def start_race() -> None:
    """move the turtles"""
    global user_bet
    continue_race = True
    winner_found = False
    while continue_race:
        for key, value in DICT_TURTLES.items():
            if not winner_found:
                value.penup()
                speed = rm.randint(5, 9)
                value.forward(speed)
                pos = value.position()
                if int(pos[0]) >= X_FINISH:
                    continue_race = False
                    winner_found = True
                    col = value.color()
                    winner_text = ''
                    if user_bet == col[0].title():
                        winner_text = ". Your bet has won!"
                    else:
                        winner_text = ". Your bet has lost :(."
                    print(f"...And the winner is \'{col[0].title()}\'{winner_text}")



SCREEN.listen()
SCREEN.onkey(start_race, 'space')
SCREEN.exitonclick()
