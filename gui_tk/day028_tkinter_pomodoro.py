""" pomodoro timetracking app"""

import os
import configparser
from tkinter import *


def def_button_start_command():
    """actions on pressing of the start button"""

def def_button_reset_command():
    """actions on pressing of the start button"""

os.system("cls")
os.chdir("gui_tk")
# print(os.getcwd())

config = configparser.ConfigParser()
config.read('config.ini')
bckg_image = os.path.join(os.getcwd(), config.get("pomodoro", "bckg_image"))
clr_white = config.get("pomodoro", "white")
clr_black = config.get("pomodoro", "black")
fnt_name = config.get("pomodoro", "font")
bckg_color = clr_black


print(bckg_image)
window = Tk()
window.title("Pomodoro time tracking app")
# window.minsize(width=400, height=400)
window.config(padx=100, pady=50, bg=bckg_color)

label_app = Label(text="Timer", font=(fnt_name, 20, "bold"), bg=clr_black, fg=clr_white)
label_app.grid(column=1, row=2)

canvas = Canvas(width=200, height=224, bg=bckg_color, highlightthickness=0)
image_bckg_app = PhotoImage(file=bckg_image)
canvas.create_image(100, 110, image=image_bckg_app)
canvas.create_text(103, 130, text="00:00", fill=clr_white, font=(fnt_name, 24, "bold"))
canvas.grid(column=1, row=3)

button_start = Button(text="Start", command=def_button_start_command, font=(fnt_name, 14, "bold"))
button_start.grid(column=0,row=4)

button_reset = Button(text="Reset", command=def_button_reset_command, font=(fnt_name, 14, "bold"))
button_reset.grid(column=2,row=4)

window.mainloop()
