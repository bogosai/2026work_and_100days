import colorgram as clg
from turtle import Turtle, Screen
import random as rm
import func.func018 as mfu
import math




clrs = []
clrs = mfu.create_list_colors_from_pic('hurst_dots.jpg', 30)

PINTURA = {"initial_x": -560,
           "initial_y": -500,
           "steps": 50,
           "dots": 10,
           "dots_size": 20,
           "method": 2,
           "methods":{1:[0, 90, 180], 2: [90, 0, 270]}
           }

Turt = Turtle()
SCREEN = Screen()
SCREEN.colormode(255)
Turt.shape('turtle')
Turt.speed(8)
Turt.penup()
Turt.setheading(225)
steps = math.sqrt((PINTURA.get("steps") * 4)**2 + (PINTURA.get("steps") * 4)**2)
print(steps)
Turt.forward(steps)

INITIAL_HEADING = 0
print(INITIAL_HEADING)
for _ in range(PINTURA.get("dots")):
    Turt.setheading(mfu.change_direction(PINTURA, PINTURA.get("method"), INITIAL_HEADING))
    mfu.pintar_dots(Turt, PINTURA.get("dots"), PINTURA.get("dots_size"), clrs, PINTURA.get("steps"))
    Turt.setheading(mfu.change_direction(PINTURA, PINTURA.get("method"), 1))
    Turt.forward(PINTURA.get("steps"))
    INITIAL_HEADING = mfu.define_heading(INITIAL_HEADING)

Turt.hideturtle()

SCREEN.exitonclick()
