import colorgram as clg
from turtle import Turtle, Screen
import random as rm


colors = clg.extract('hurst_dots.jpg', 30)

clrs = []
# print(colors)

for col in colors:
    c = col.rgb
    tup = ()
    i = 0
    for i in range(3):
        tup += (c[i],)
    clrs.append(tup)

# print(clrs)

def change_direction(angl:int) -> int:
    """reverse direction"""    
    if angl == 0:
        return 180
    return 0

def test_obj(obj):
    print(obj.position())


turt = Turtle()
screen = Screen()
screen.colormode(255)

pintura = {"initial_x": -560,
           "initial_y": -500,
           "step": 50,
           "dots": 10,
           "dots_size": 20
           }

turt.shape('turtle')
turt.speed(8)
turt.teleport(pintura.get("initial_x"), pintura.get("initial_y"))
turt.penup()

turt.setheading(0)

for y in range(pintura.get("dots")):
    for x in range(pintura.get("dots")):
        print(x)
        hding = int(turt.heading())
        turt.dot(pintura.get("dots_size"), rm.choice(clrs))
        if x == pintura.get("dots") - 1:
            turt.setheading(90)
            turt.forward(pintura.get("step"))
            turt.setheading(change_direction(hding))
        else:
            turt.forward(pintura.get("step"))
turt.hideturtle()

test_obj(turt)

    # if x
    # change_direction(turt, step)


screen.exitonclick()
