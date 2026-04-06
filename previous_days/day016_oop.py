"""buying coffee machine"""

from coffee.menu import Menu, MenuItem
from coffee.coffee_maker import CoffeeMaker
from coffee.money_machine import MoneyMachine

import math as m
import os
import random as rm
import func.var016 as mv
import func.func016 as mfu
import copy as cp
# from prettytable import PrettyTable as ptyt

os.system('cls')

DICT_DRINKS = mv.DICT_COFFEE_DRINKS
DICT_ANS_BOOL = mv.DICT_ANSWERS_N_Y
DICT_ANS_OPT = mv.DICT_ANSWERS_OPTIONS
DICT_MACH_RES = mv.DICT_MACHINE_RES
DICT_MONEY_CONV = mv.DICT_MONEY_CONV
BANNER = mv.GAME_BANNER

for key, value in DICT_DRINKS.items():
    print(key)
    print(value)

MN = Menu()
CM = CoffeeMaker()
MM = MoneyMachine()
is_on = True
while is_on:
    inp = input(f'\nwhat do want {MN.get_items()}: ')
    if inp == "off":
        is_on = False
    elif inp == 'report':
        CM.report()
        MM.report()
    else:
        drink = MN.find_drink(inp)
        if CM.is_resource_sufficient(drink):
            if MM.make_payment(drink.cost):
                CM.make_coffee(drink)

    


# MenuItem = MenuItem(key, DICT_DRINK, milk, coffee, cost)
# MoneyMachine = CoffeeMaker()
# Menu = Menu()