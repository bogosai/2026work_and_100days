"""buying coffee machine"""

import math as m
import os
import random as rm
import func.var015 as mv
import func.func015 as mfu

os.system('cls')

DICT_DRINKS = mv.DICT_COFFEE_DRINKS
DICT_ANS_BOOL = mv.DICT_ANSWERS_N_Y
DICT_ANS_OPT = mv.DICT_ANSWERS_OPTIONS
DICT_MACH_RES = mv.DICT_MACHINE_RES
DICT_MONEY_CONV = mv.DICT_MONEY_CONV
BANNER = mv.GAME_BANNER


CONTINUE_PLAYING_BOOL = True
game = mfu.f_generate_machine(DICT_MACH_RES, DICT_DRINKS)
COUNT_GAMES = 0
OPTION = ''
print(mfu.f_game_banner(BANNER))
print(game)
while CONTINUE_PLAYING_BOOL:
    OPTION = mfu.f_check_options(DICT_ANS_OPT)
    if OPTION in DICT_ANS_OPT["drinks"]:
        game = mfu.f_check_resources(game, OPTION, DICT_MONEY_CONV)
        print(game)
    else:
        if OPTION == "refill":
            mfu.f_refill(game)
            print(f'\n{game}')
        elif OPTION == "report":
            mfu.f_report(game)
        elif OPTION == "off":
            CONTINUE_PLAYING_BOOL = False
            print("Switching off.....")
