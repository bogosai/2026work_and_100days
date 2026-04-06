from copy import deepcopy as dp
import random as rm
from turtle import Turtle, Screen
import colorgram as clg
import math
import os



def create_turtle_gameover(scr:int) -> None:
    """show gameover turtle"""
    gameover_turtle = Turtle()
    gameover_turtle.penup()
    gameover_turtle.color("white", "white")
    gameover_turtle.shape("square")
    gameover_turtle.teleport(-240, 0)
    gameover_turtle.shapesize(stretch_wid=0.01, stretch_len=0.01, outline=1)
    gameover_turtle.write(f"GAME OVER. Your current score: {scr}", font=("Arial", 20, "bold"))
    # SCORE_TURTLE.hideturtle()

def create_turtle_score() -> None:
    """generate score turtle"""
    score_trtl = Turtle()
    score_trtl.hideturtle()
    score_trtl.color("white", "white")
    score_trtl.shape("square")
    score_trtl.shapesize(stretch_wid=0.01, stretch_len=0.01, outline=1)
    score_trtl.penup()
    score_trtl.teleport(-80, 270)
    score_trtl.showturtle()
    score_trtl.write("Your current score: 0", font=("Arial", 16, "bold"))
    return score_trtl

def check_outside_screen(ttl:object, x_scr_lim:int, y_scr_lim:int) -> bool:
    """check if turtle is inside the screen"""
    if (abs(int(ttl.xcor())) >= abs(int(x_scr_lim/2) - 20)
        or abs(int(ttl.ycor())) >= abs(int(y_scr_lim/2) - 20)):
        # or not cont_mov
        # or not cont_gam):
        print("test")
        return True
    return False

def check_main_turtle_eat_dot(ttl:object,x_coord:int, y_coord:int, dot_sz:int) -> bool:
    """check if dot was eaten"""
    if ((x_coord - dot_sz/2 <= int(ttl.xcor()) <= x_coord + dot_sz/2)
        and (y_coord - dot_sz/2 <= int(ttl.ycor()) <= y_coord + dot_sz/2)):
        return True
    return False

def update_turtle_score(trtl:object, scr:int) -> None:
    """update score"""
    trtl.clear()
    trtl.write(f"Your score is: {scr}", font=("Arial", 16, "bold"))

def create_turtle_main():
    """create main turtle"""
    ttl = []
    init_pos = 0
    for _ in range(3):
        turt = Turtle(shape = 'square')
        turt.penup()
        turt.color("white")
        turt.setposition(init_pos, 0)
        ttl.append(turt)
        init_pos -= 20
    return ttl

def update_tirtle_main(ttl:list, ttl_len:int) -> None:
    """update main turtle"""
    ttl.append(Turtle(shape="square"))
    ttl[ttl_len].penup()
    ttl[ttl_len].color("white")

def create_turtle_food(fd:list, dot_nb:int, dot_sz:int, x_coord:int, y_coord:int) -> None:
    """create food turtle"""
    if dot_nb > 0:
        print("hide previous")
        fd[dot_nb - 1].hideturtle()
        fd[dot_nb - 1].clear()
    trtl = Turtle()
    trtl.hideturtle()
    trtl.shape('circle')
    trtl.color("white")
    trtl.teleport(x_coord, y_coord)
    trtl.dot(dot_sz,"white")
    trtl.showturtle()
    fd.append(trtl)

def create_new_food_coordinates() -> list:
    """new coordinates for food"""
    coord = []
    coord.append(rm.randint(-250, 250))
    coord.append(rm.randint(-250, 250))
    return coord
