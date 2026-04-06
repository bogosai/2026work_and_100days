"""higher lower game"""

import os
import random as rm
import func.func014 as mfu
import func.var014 as mv


def f_check_pos_or_neg(di:dict, que:str) -> str:
    """check whether answer is yes or not"""
    final_answer = input(f'\n{que} ')
    while (final_answer.lower() not in di["POSITIVE"]
           and final_answer.lower() not in di["NEGATIVE"]
           ):
        final_answer = input(f'\n{que}? ')
    return bool(final_answer in di["POSITIVE"])

def f_game_banner(ban:str) -> str:
    """print banner"""
    # os.system('cls')
    return f'\n{ban}'

def f_choose_2_partipants(ptp:list) -> list:
    """get 2 random participants"""
    return rm.sample(ptp, 2)

def f_identify_winner(gm:dict, g_count:int) -> dict:
    """choose winner from two participants"""
    winner = ''
    answer = ''
    winner = f_compare_participants(gm["games"][g_count]["participants"])
    while answer.lower() not in mv.LIST_ANSWERS_OPTIONS:
        answer = input('\nWho has the most followers? Type A or B: ')
    if answer.lower() == winner:
        gm["score"] += 1
        gm["games"][g_count]["result_message"] = f'You are right! Current score: {gm["score"]}.'
    else:
        gm["score"] -= 1
        gm["games"][g_count]["result_message"] = f"You are wrong! Current score: {gm["score"]}."
    return gm

def f_compare_participants(ptp:list) -> str:
    """compare participants"""
    if ptp[0].get("follower_count") > ptp[1].get("follower_count"):
        return "a"
    return "b"

def f_generate_game_dict() -> dict:
    """generate game dictionary"""
    gm = {}
    gm["score"] = 0
    gm["count_games"] = 0
    gm["games"] = {}
    return gm

def f_generate_game(gm:dict, ptp:list, g_count:int) -> dict:
    """generate game dictionary"""
    gm["games"][g_count] = {}
    gm["games"][g_count]["result_message"] = ''
    gm["games"][g_count]["participants"] = mfu.f_choose_2_partipants(ptp)
    return gm
