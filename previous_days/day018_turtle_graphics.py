"""tutle playing"""

from turtle import Turtle, Screen
import random as rm
# import tkinter as tk



turt = Turtle()

SCREEN_TURT = Screen()
SCREEN_TURT.colormode(255)

turt.shape('turtle')
turt.speed(11)


# for a in range(4):
#     for b in range(50):
#         if b%2 > 0:
#             turt.pendown()
#             turt.forward(2)
#         else:
#             turt.penup()
#             turt.forward(2)
#     turt.right(90)



def random_color_generator() -> tuple:
    """random color tuple generator"""
    r = rm.randint(20, 200)
    g = rm.randint(20, 200)
    b = rm.randint(20, 200)
    return (r, g, b)



col = ["Red", "Blue", "Green", "Orange", "Purple", "Pink", "Brown", "Black", "White", "Gray", "Lavender", "Indigo", "Tomato"]


# for a in range(3, 10):
#     turt.pencolor(col[i])
#     for b in range(1, a + 1):
#         turt.forward(100)
#         turt.right(360/a)
#     i += 1

# angle = [turt.left, turt.right]
# turt.pendown()
# turt.pensize(10)
# for i in range(200):
#     col_val = random_color_generator()
#     turt.pencolor(col_val)
#     turt.forward(rm.randint(50, 100))
#     angle_choice = rm.randint(0, 1)
#     angle[angle_choice](90)
#     print(turt.position())
#     pos = turt.position()
#     if pos[0] > 500 or pos[1] > 500 or pos[0] < -500 or pos[1] < -500:
#         turt.teleport(0, 0)


for i in range(0, 365, 5):
    turt.pencolor(random_color_generator())
    turt.circle(80)
    turt.home()
    turt.left(i)



SCREEN_TURT.exitonclick()
