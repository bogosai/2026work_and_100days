"""higher lower game"""

import os
import random as rm
import math as mat
import func.func014 as mfu
import func.var014 as mv
import copy as cp


def f_check_pos_or_neg(di:dict, que:str) -> str:
    """check whether answer is yes or not"""
    final_answer = input(f'\n{que} ')
    while (final_answer.lower() not in di["POSITIVE"]
           and final_answer.lower() not in di["NEGATIVE"]
           ):
        final_answer = input(f'\n{que}? ')
    return bool(final_answer in di["POSITIVE"])

def f_check_options(opts:list)->str:
    """check if the option type is valid"""
    opt = ''
    opts_str = ''
    ind = 0
    size_opts_str = len(opts["drinks"])
    for act in opts["drinks"]:
        if ind == size_opts_str - 1:
            opts_str += act
        else:
            opts_str += f'{act}/'
        ind += 1
    while opt.lower() not in opts["drinks"] and opt.lower() not in opts["actions"]:
        opt = input(f'What would you like? {opts_str}: ')
    return opt.lower()

def f_game_banner(ban:str) -> str:
    """print banner"""
    # os.system('cls')
    return f'\n{ban}'

def f_generate_machine(res:dict, drnk:dict) -> dict:
    """generate coffee machine"""
    mc = {}
    mc["income"] = 0
    mc["resources"] = cp.deepcopy(res)
    mc["drinks"] = cp.deepcopy(drnk)
    mc["limits"] = cp.deepcopy(res)
    return mc

def f_check_resources(mc:dict, drnk:str, mny:dict) -> bool:
    """check that resources are sufficient for a drink"""
    result = True
    for res in mc["resources"]:
        if mc["drinks"][drnk]["ingredients"].get(res):
            if mc["resources"][res].get("capacity") < mc["drinks"][drnk]["ingredients"].get(res):
                mc["resources"][res]["status"] = False
                result = False
    if result:
        f_pay_4_coffee(mc, drnk, mny)
    else:
        f_list_insuffient_resources(mc, drnk)
    return mc

def f_update_resources(mc:dict, drnk:str) -> dict:
    """update coffee mach resources on sell"""
    for res in mc["resources"]:
        if mc["drinks"][drnk]["ingredients"].get(res):
            mc["resources"][res]["capacity"] -= mc["drinks"][drnk]["ingredients"].get(res)
    mc["income"] += mc["drinks"][drnk].get("cost")
    return mc

def f_list_insuffient_resources(mc:dict, drnk:str) -> dict:
    """list unsufficient resources"""
    for res in mc["resources"]:
        if not mc["resources"][res].get("status"):
            print(f'Not enough of {res.title()}: {mc["resources"][res].get("capacity")}. {drnk.title()} needs {mc["drinks"][drnk]["ingredients"].get(res)}')
    return None

def f_refill(mc:dict) -> dict:
    """refill missing ingredients"""
    missing_qty = 0
    cost = 0
    for res in mc["resources"]:
        if not mc["resources"][res].get("status"):
            missing_qty = mc["limits"][res].get("capacity") - mc["resources"][res].get("capacity")
            cost = round(missing_qty * mc["limits"][res].get("cost") / mc["limits"][res].get("capacity"), 2)
            mc["resources"][res]["status"] = True
            mc["resources"][res]["capacity"] += missing_qty
            mc["income"] -= cost
    return mc

def f_report(mc:dict) -> None:
    """report on the resources of the coffee machine"""
    for res in mc["resources"]:
        print(f'{res.title()}: {mc["resources"][res].get("capacity")}.')
    print(f'Income: {mc["income"]}.')

def f_pay_4_coffee(mc:dict, drnk:str, mny:dict) -> dict:
    """pay for resources"""
    cost = mc["drinks"][drnk].get("cost")
    total = 0
    print(f'\nPlease insert coins. Total is: {cost}.')
    for key, value in mny.items():
        total += round(int(input(f'How many {key}\'s: ')) * value, 2)
    if cost > total:
        print(f'\nYou\'ve inserted {total}. This is not enough. Please remove money from coffee machine.')
    elif cost < total:
        mc = f_update_resources(mc, drnk)
        print(f'\nYou\'ve inserted {total}. Here is your change: {total - cost}.')
        print(f'\nHere is your {drnk}. Enjoy!')
    else:
        mc = f_update_resources(mc, drnk)
        print(f'\nHere is your {drnk}. Enjoy!')
    return mc
