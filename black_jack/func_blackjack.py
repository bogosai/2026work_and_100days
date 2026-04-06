"""
these are functions for Black Jack
"""

import os
import random as rm
# import var_blackjack as mv

def f_deal_cards(d:dict, usr:str, nb_cards:int) -> dict:
    """deal two random cards to user"""
    crds = rm.sample(list(d["game_deck"].keys()), nb_cards)
    if usr == 'dealer':
        d["dealer"]["cards"] += crds
    else:
        if nb_cards == 1:
            d["users"][usr]["cards"] += crds
        else:
            d["users"][usr]["cards"] = crds
    d = f_pop_deck(d, crds)
    d = f_cal_cur_hand(d, usr)
    return d

def f_pop_deck(d:dict, l:list)-> dict:
    """remove dealed cards from the dictionary"""
    for c in l:
        d["game_deck"].pop(c)
    return d

def f_cal_cur_hand(d:dict, usr:str) -> dict:
    """calculate a hand"""
    if usr != "dealer":
        d["users"][usr]["total"] = 0
        for c in d["users"][usr]["cards"]:
            if c not in ['AS', 'AH', 'AC', 'AD']:
                d["users"][usr]["total"] += d["dict_deck_full"].get(c)[0]
        for c in d["users"][usr]["cards"]:
            if c in ['AS', 'AH', 'AC', 'AD']:
                d["users"][usr]["total"] += d["dict_deck_full"].get(c)[0]
                if d["users"][usr]["total"] > 21:
                    d["users"][usr]["total"] -= d["dict_deck_full"].get(c)[0]
                    d["users"][usr]["total"] += d["dict_deck_full"].get(c)[1]
    else:
        d["dealer"]["total"] = 0
        for c in d["dealer"]["cards"]:
            if c not in ['AS', 'AH', 'AC', 'AD']:
                d["dealer"]["total"] += d["dict_deck_full"].get(c)[0]
        for c in d["dealer"]["cards"]:
            if c in ['AS', 'AH', 'AC', 'AD']:
                d["dealer"]["total"] += d["dict_deck_full"].get(c)[0]
                if d["dealer"]["total"] > 21:
                    d["dealer"]["total"] -= d["dict_deck_full"].get(c)[0]
                    d["dealer"]["total"] += d["dict_deck_full"].get(c)[1]
    return d



def f_game_start_banner(logo: str) -> None:
    """start screen"""
    os.system('cls')
    print(logo)


def f_check_pos_or_neg(di:str, msg:str) -> str:
    """check whether answer is yes or not"""
    final_answer = input(f'\n{msg}? ')
    while (final_answer.lower() not in di["POSITIVE"]
           and final_answer.lower() not in di["NEGATIVE"]
           ):
        final_answer = input(f'\n{msg}? ')
    return final_answer

def f_create_player_list(nb_u:int, bank:int, gm:dict, dck:dict) -> dict:
    """create list of players"""    
    gm["users"] = {}
    for i in range(nb_u):
        usr = str(input(f'Name of user {i + 1}? ')).title()
        gm["users"][i] = {}
        gm["users"][i]["name"] = usr
        gm["users"][i]["cards"] = []
        gm["users"][i]["total"] = 0
        gm["users"][i]["bank"] = bank
        gm["users"][i]["bust"] = False
        gm["users"][i]["21"] = False
        gm["users"][i]["active"] = True
    gm["dealer"] = {}
    gm["dealer"]["cards"] = []
    gm["dealer"]["total"] = 0
    gm["dealer"]["bank"] = 0
    gm["dealer"]["bust"] = False
    gm["dealer"]["21"] = False
    gm["dict_deck_full"] = dck
    gm["game_deck"] = dck.copy()
    gm["nb_users_active"] = 0
    return gm

def f_reinitiate_players(plrs:dict) -> dict:
    """reinitiate list of players"""
    for usr in plrs["users"]:
        plrs["users"][usr]["cards"] = []
        plrs["users"][usr]["total"] = 0
        plrs["users"][usr]["bust"] = False
        plrs["users"][usr]["21"] = False
        plrs["users"][usr]["active"] = True
    plrs["dealer"]["cards"] = []
    plrs["dealer"]["total"] = 0
    plrs["dealer"]["bust"] = False
    plrs["dealer"]["21"] = False
    plrs["dealer"]["active"] = True
    plrs["game_deck"] = plrs["dick_deck_full"].copy()
    plrs["nb_users_active"] = 0
    return plrs

def f_update_player(usr:str, gm:dict, bst:bool, bj:bool, bt:int) -> dict:
    """update player state based on situtation in the game """    
    if bst:
        gm["users"][usr]["active"] = False
        gm["users"][usr]["bust"] = bst
    elif bj:
        gm["users"][usr]["active"] = False
        gm["users"][usr]["bust"] = bst
    else:
        gm["users"][usr]["bank"] += bt
        gm["dealer"]["bank"] -= bt
    return gm
