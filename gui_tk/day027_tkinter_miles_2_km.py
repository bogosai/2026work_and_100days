
"""testing gui with tkinter"""

from tkinter import *


def button1_km_to_miles_clicked():
    """what happens when button1 is clicked"""
    # my_label1["text"] = "Button1 got cliked"
    # my_label1["text"] = my_entry1.get()
    print(f"button1_km_to_miles_clicked - {my_entry1.get()}. Is it a number? - {isinstance(my_entry1.get(), (float, int))}")
    val = 0
    try:
        val = float(my_entry1.get())
    except ValueError:
        my_label1.config(text="it is not a float or int number")
    else:
        print("inside the 'if' button1_km_to_miles_clicked")
        res = round(val * 1000 / 1609.344, 2)
        txt = f"{val} kms equals to {res} miles"
        my_label1.config(text=txt)

def button2_miles_to_kms_clicked():
    """what happens when button1 is clicked"""
    # my_label1["text"] = "Button1 got cliked"
    # my_label1["text"] = my_entry1.get()
    print(f"button2_miles_to_kms_clicked - {my_entry1.get()}. Is it a number? - {isinstance(my_entry1.get(), (float, int))}")
    val = 0
    try:
        val = float(my_entry1.get())
    except ValueError:
        my_label1.config(text="it is not a float or int number")
    else:
        print("inside the 'if' button1_km_to_miles_clicked")
        res = round(val * 1609.344 / 1000, 2)
        txt = f"{val} miles equals to {res} kms"
        my_label1.config(text=txt)

def get_my_entry1():
    """try to capture the my_entry1 value"""



window = Tk()

window.title("my first GUI Pro")
window.minsize(width=500, height=300)
window.config(padx=100, pady=100)

my_button1 = Button(text="Miles to kms", command=button2_miles_to_kms_clicked)
my_button1.grid(column=1,row=0)
my_button2 = Button(text="kms to miles", command=button1_km_to_miles_clicked)
my_button2.grid(column=4,row=0)
my_entry1 = Entry(text="write something")
my_entry1.grid(column=3, row=0)
my_label1 = Label(text="result", font=("Arial", 18, "bold"))
my_label1.grid(column=3, row=3)

window.mainloop()
