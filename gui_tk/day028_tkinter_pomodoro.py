""" pomodoro timetracking app"""

import configparser
from tkinter import *

config = configparser.ConfigParser()
config.read('config.ini')


window = Tk()
window.title("Pomodoro time tracking app")
window.minsize(width=500, height=300)
window.config(padx=100,pady=100)
canvas = Canvas(width=500, height=300)
canvas.create_image


window.mainloop()
