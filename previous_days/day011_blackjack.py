"""
this is 100 days programming course
black jack
"""

import os
import random as rm
import black_jack.var_blackjack as mv
import black_jack.func_blackjack as mfu


USER_BANK = 100
USER_BET_LIMIT = 2

def f_back_jack(d:dict, user_bank:int, user_bet: int)->None:
    """play Black Jack"""        
    dict_deck_full = d
    u_bank = user_bank
    q_continueplaying = True
    while q_continueplaying:
        dict_deck = d.copy()        
        user_cards = []
        comp_cards = []
        total_user = 0
        total_comp = 0
        bet = user_bet
        mfu.f_game_start_banner(mv.BLACKJACK_LOGO, dict_deck_full, u_bank)
        u_bank -= bet
        q_continuedealing = True
        q_continueplaying = True
        q_onemoregame = ''
        card = []
        user_bast = False
        comp_bast = False
        print("Place your bets")
        print(f'\nYour bet is {bet}')
        print(f'\nYour bank is: {u_bank}\n')
        user_cards = mfu.f_dict_deck(d)
        dict_deck = mfu.f_pop_deck(dict_deck, user_cards)
        comp_cards = mfu.f_deal_1_card(dict_deck)
        dict_deck = mfu.f_pop_deck(dict_deck, comp_cards)
        print(f'\nYour cards {user_cards}')
        print(f'\nComputer cards {comp_cards}')
        total_user = mfu.f_cal_cur_hand(dict_deck_full, user_cards)
        total_comp = mfu.f_cal_cur_hand(dict_deck_full, comp_cards)
        print(f'User total is {total_user}, while computer has {total_comp}')
        if total_user == 21:
            user_bank += bet * 2
            print(f'User won with {total_user} Your bank is: {u_bank}')
        else:
            while q_continuedealing:
                q_onemorecard = mfu.f_check_pos_or_neg(mv.DICT_ANSWERS)
                if q_onemorecard in mv.DICT_ANSWERS["POSITIVE"]:
                    card = mfu.f_deal_1_card(dict_deck)
                    user_cards += card
                    print(user_cards)
                    dict_deck = mfu.f_pop_deck(dict_deck, card)
                    total_user = mfu.f_cal_cur_hand(dict_deck_full, user_cards)
                    print(f'You currently have {total_user}')
                    if total_user > 21:
                        user_bast = True
                        print(f'You are bast with {total_user}. Your bank is now: {u_bank}')
                        q_continuedealing = False
                    elif total_user == 21:
                        u_bank += bet * 2
                        print(f'You won {total_user}. Your bank is now: {u_bank}')
                        q_continuedealing = False
                else:
                    q_continuedealing = False
            if not user_bast and total_user != 21:
                while (
                    (total_comp < total_user or total_comp == 17)
                    and total_comp < 21
                    and not comp_bast
                    ):
                    card = mfu.f_deal_1_card(dict_deck)
                    comp_cards += card
                    print(comp_cards)
                    dict_deck = mfu.f_pop_deck(dict_deck, card)
                    total_comp = mfu.f_cal_cur_hand(dict_deck_full, comp_cards)
                    if total_comp > 21:
                        u_bank += bet * 2
                        comp_bast = True
                        print(f'Computer is bast with {total_comp}. Your bank now is: {u_bank}')
                if not comp_bast:
                    if total_comp > total_user:
                        print(f'User lost with {total_user}, against computer with {total_comp}. Your bank is: {u_bank}')
                    elif total_comp == total_user:
                        u_bank += bet
                        print(f'User draw with {total_user}, with computer with {total_comp}. Your bank is: {u_bank}')
                    else:
                        u_bank += bet * 2
                        print(f'User won with {total_user}, against computer with {total_comp}. Your bank is: {u_bank}')
        while q_onemoregame.lower() not in mv.DICT_ANSWERS["POSITIVE"] and q_onemoregame not in mv.DICT_ANSWERS["NEGATIVE"]:
            q_onemoregame = ''
            q_onemoregame = input('\nOne more GAME?')
        if q_onemoregame in mv.DICT_ANSWERS["NEGATIVE"]:
            q_continueplaying = False
            print(f'\nYour final bank is {u_bank}')
            f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT)

print(f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT))
