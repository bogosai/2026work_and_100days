"""coffee machine class test"""

import os
from func.classes.MyClasses import CoffeeMachine as CM

#{name:{"water":water, "milk": milk, "coffee": coffee, "sugar": sugar, "cost": cost}},

# DICT_DRINKS = {
#     "latte":{"water": 200, "milk": 150, "coffee": 24, "sugar": 5, "cost": 2.5},
#     "cappuccino":{"water": 250, "milk": 50, "coffee": 24, "sugar": 5, "cost": 3.0},
#     "espresso":{"water": 50, "milk": 0, "coffee": 18, "sugar": 0, "cost": 1.5}
#     }

s = CM("latte", 200, 150, 24, 5, 2.5)
s.insert_new_drink_recipe("cappuccino", 250, 50, 24, 5, 3.0)
s.insert_new_drink_recipe("espresso", 50, 0, 18, 0, 1.5)

# s = CM(DICT_DRINKS)

drinks_4_prompt_line = s.list_concat_drinks()

continue_brewing = True
while continue_brewing:
    os.system("cls")
    print(s.menu)
    opt = str(input(f"What would you like {drinks_4_prompt_line}: "))

    if s.check_drink_exists(opt):
        if s.check_resources(opt):
            if s.update_make_payment(opt):
                s.update_res_serve_order(opt)
    elif s.check_option_exists(opt):
        if opt == "off":
            continue_brewing = False
        elif opt == "report":
            s.print_resources()
        elif opt == "refill":
            s.update_refill_resources()
    else:
        print(f"\nNo such option \'{opt}\'.")
