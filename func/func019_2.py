"""functions for day018 hurst 2"""

from copy import deepcopy as dp
import colorgram as clg
from turtle import Turtle
import random as rm
import colors as c
import math as mth
import func.var019 as mv
# from matplotlib.colors import to_rgb


LIST_COLORS = mv.LIST_COLORS
LIST_TURTLE_NAMES = mv.LIST_TURTLE_NAMES

LIST_COL_COPY = dp(LIST_COLORS)
LIST_NAMES_COPY = dp(LIST_TURTLE_NAMES)

def classes_create() -> dict:
    """create turtle classes"""
    Turt1 = Turtle()
    Turt2 = Turtle()
    Turt3 = Turtle()
    Turt4 = Turtle()
    Turt5 = Turtle()
    Turt6 = Turtle()
    trtl = {
        1: Turt1,
        2: Turt2,
        3: Turt3,
        4: Turt4,
        5: Turt5,
        6: Turt6
        }
    name = ''
    for key, value in trtl.items():
        color = rm.choice(LIST_COL_COPY)
        LIST_COL_COPY.pop(LIST_COL_COPY.index(color))
        value.color(color)
        print(f"{color}")
        value.shape('turtle')
    return trtl

def read_colors_text() -> list:
    """read text variables for colors"""
    dict_text = {}
    list_colors = []
    i = 0
    for _ in c.text.splitlines():
        dict_text[i] = _.split("\t")
        if len(dict_text[i]) >= 3:
            list_colors.append(dict_text[i][1])
        i += 1
    return list_colors










