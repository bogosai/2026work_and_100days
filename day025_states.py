import os
import csv
import pandas as pd
import statistics as stat
import turtle
import gc
from datetime import datetime

def update_date_time(tm:bool) -> str:
    """calculate datetime for new game"""
    now_date_time = datetime.now()
    if tm:
        return str(now_date_time.strftime("%Y/%m/%d-%H:%M:%S"))
    return str(now_date_time.strftime("%Y%m%d"))


os.system("cls")

os.chdir("C:\\Users\\lekha\\OneDrive\\Documents\\python\\100days\\csv")
print(os.getcwd())

data_frame = pd.read_csv('50_states.csv')
os.chdir("C:\\Users\\lekha\\OneDrive\\Documents\\python\\100days\\")
LIST_ALL_STATES = data_frame.state.to_list()
print(LIST_ALL_STATES)

print(data_frame)
TURT = turtle.Turtle()
SCREEN = turtle.Screen()
SCREEN.title("USA")
IMAGE = "C:\\Users\\lekha\\OneDrive\\Documents\\python\\100days\\images\\blank_states_iMg.gif"
SCREEN.addshape(IMAGE)
TURT.shape(IMAGE)
TURT_LIST = []
# SCREEN.setup(height = X_SCREEN_LIMIT, width = X_SCREEN_LIMIT)
# SCREEN.tracer(0)
# SCREEN.bgcolor("black")
# SCREEN.listen()


NB_STATES = 50
NB_ATTEMPTS = 0
NB_ERRORS = 3
ERROR_NB = 0
GUESSED_STATES = []

while NB_ATTEMPTS < NB_STATES and ERROR_NB < NB_ERRORS:
    STATE_NAME = str(SCREEN.textinput("Guess the state", "State name")).title()
    print(f"you have entered {STATE_NAME}")
    QUERY_TEXT = f"state == '{STATE_NAME}'"
    GUESS = data_frame.query(QUERY_TEXT)
    NB_ATTEMPTS += 1
    if STATE_NAME.lower() == "" or len(GUESS) == 0:
        ERROR_NB += 1
    else:
        if STATE_NAME not in GUESSED_STATES:
            GUESSED_STATES.append(STATE_NAME)
            turt = turtle.Turtle(shape = 'square')
            turt.penup()
            turt.shapesize(stretch_wid=0.01, stretch_len=0.01, outline=1)
            turt.color("Black")
            # turt.teleport(GUESS["x"].values[0], GUESS["y"].values[0])
            # turt.write(f"{GUESS["state"].values[0]}", font=("Arial", 10, "bold"))
            turt.teleport(GUESS.x.item(), GUESS.y.item())
            turt.write(f"{GUESS.state.item()}", font=("Arial", 8, "bold"))
            del GUESS
            gc.collect()
            print(GUESSED_STATES)

#####
if len(GUESSED_STATES) > 0:
    MISSED_STATES = list(set(LIST_ALL_STATES) - set(GUESSED_STATES))
    DF_MISSED_STATES = pd.DataFrame(MISSED_STATES, columns = ["missed states"])
    DF_MISSED_STATES.to_csv("missed_states.csv")
    with open(f"missed_states-{update_date_time(False)}.txt", "a+") as f:
        f.write(f"\n{update_date_time(True)} {MISSED_STATES}")

print(f"you have missined these states: {MISSED_STATES}")

SCREEN.mainloop()
