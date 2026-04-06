"""game"""

# from copy import deepcopy as dp
import random as rm
# from turtle import Turtle, Screen
from turtle import Screen
# import colorgram as clg
# import math
import os
import time as t
from func.func022_1 import Player1, Player2, Player1Score, Player2Score, Ball

os.system("cls")





SCR_HEIGHT = 600
SCR_WIDTH = 800


PLAYER_SEGMENTS = 5
DOT_SIZE = 20
PLAYER_DISTANCE = 28

SCREEN = Screen()
SCREEN.setup(height = SCR_HEIGHT, width = SCR_WIDTH)
SCREEN.tracer(0)
SCREEN.bgcolor("black")
SCREEN.listen()

PLAYER1 = Player1(PLAYER_SEGMENTS, DOT_SIZE, SCR_HEIGHT,SCR_WIDTH)
PLAYER2 = Player2(PLAYER_SEGMENTS, DOT_SIZE, SCR_HEIGHT,SCR_WIDTH)

P1_SCORE = Player1Score(SCR_HEIGHT, SCR_WIDTH)
P2_SCORE = Player2Score(SCR_HEIGHT, SCR_WIDTH)

PELOTA = Ball(DOT_SIZE, SCR_HEIGHT, SCR_WIDTH)

# SCREEN.ontimer("")

while PELOTA.continue_moving:
    SCREEN.onkey(PLAYER1.look_up, "w")
    SCREEN.onkey(PLAYER1.look_down, "s")
    SCREEN.onkey(PLAYER1.look_forward, "d")
    SCREEN.onkey(PLAYER1.look_backwards, "a")
    SCREEN.onkey(PLAYER1.look_135, "q")
    SCREEN.onkey(PLAYER1.look_45, "e")
    SCREEN.onkey(PLAYER1.look_225, "z")
    SCREEN.onkey(PLAYER1.look_315, "c")

    SCREEN.onkey(PLAYER2.look_up, "8")
    SCREEN.onkey(PLAYER2.look_down, "2")
    SCREEN.onkey(PLAYER2.look_backwards, "4")
    SCREEN.onkey(PLAYER2.look_forward, "6")
    SCREEN.onkey(PLAYER2.look_135, "7")
    SCREEN.onkey(PLAYER2.look_45, "9")
    SCREEN.onkey(PLAYER2.look_225, "1")
    SCREEN.onkey(PLAYER2.look_315, "3")


    PELOTA.move_the_ball()
    if PELOTA.check_bottom_flor_contact():
        PELOTA.update_rebound_from_top_bottom()
    PLAYER_REBOU_SEGMENT = 0
    ##### CHECK IF PLAYER1 HITS
    for _ in PLAYER1.player:
        if PELOTA.distance(_.position()) < PLAYER_DISTANCE and not PLAYER1.hit:
            player_speed = PLAYER1.player[0].speed()
            player_heading = PLAYER1.player[0].heading()
            print(f"Player 1. Heading {player_heading} and speed {player_speed}. Ball heading {PELOTA.heading()} and speed {PELOTA.speed()}. Hit ball with segment {PLAYER_REBOU_SEGMENT}. Player hits {PLAYER1.hits}")
            PELOTA.update_angle_on_player_rebound(player_heading, player_speed, PLAYER_REBOU_SEGMENT, PLAYER_SEGMENTS, PLAYER1.side)
            PLAYER1.update_player_hit()
            PLAYER2.remove_player_hit()
        PLAYER_REBOU_SEGMENT += 1
    PLAYER_REBOU_SEGMENT = 0
    ##### CHECK IF PLAYER2 HITS
    for _ in PLAYER2.player:
        if PELOTA.distance(_.position()) < PLAYER_DISTANCE and not PLAYER2.hit:
            player_speed = PLAYER2.player[0].speed()
            player_heading = PLAYER2.player[0].heading()
            print(f"Player 2. Heading {player_heading} and speed {player_speed}. Ball heading {PELOTA.heading()} and speed {PELOTA.speed()}. Hit ball with segment {PLAYER_REBOU_SEGMENT}. Player hits {PLAYER1.hits}")
            PELOTA.update_angle_on_player_rebound(player_heading, player_speed, PLAYER_REBOU_SEGMENT, PLAYER_SEGMENTS, PLAYER2.side)
            PLAYER2.update_player_hit()
            PLAYER1.remove_player_hit()
        PLAYER_REBOU_SEGMENT += 1
    ##### CHECK IF SCORED
    if PELOTA.check_goal():
        if PELOTA.xcor() > 0:
            P1_SCORE.update_score()
            print("p1 scored")
        else:
            P2_SCORE.update_score()
            print("p1 scored")
        PLAYER1.update_restore_initial_pos()
        PLAYER2.update_restore_initial_pos()

        

    # PELOTA.move_the_ball()
    t.sleep(0.2)
    SCREEN.update()
SCREEN.exitonclick()
