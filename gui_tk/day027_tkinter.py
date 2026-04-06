
"""testing gui with tkinter"""

import tkinter


def button1_clicked():
    """what happens when button1 is clicked"""
    my_label1["text"] = "Button1 got cliked"
    my_label1["text"] = my_entry1.get()


def get_my_entry1():
    """try to capture the my_entry1 value"""



window = tkinter.Tk()

window.title("my first GUI Pro")
window.minsize(width=500, height=300)

my_label1 = tkinter.Label(text="new label", font=("Arial", 10, "bold"))
my_label1.grid(column=0, row=0)
my_button1 = tkinter.Button(text="click me", command=button1_clicked)
my_button1.grid(column=1,row=1)
my_button2 = tkinter.Button(text="click me", command=button1_clicked)
my_button2.grid(column=2,row=0)
my_entry1 = tkinter.Entry(text="write something")
my_entry1.grid(column=3, row=3)

window.mainloop()
