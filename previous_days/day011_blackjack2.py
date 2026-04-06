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
    game = {}
    dict_deck_full = d
    dict_deck = []
    u_bank = user_bank
    q_continueplaying = True
    mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
    nb_users = int(input('How many users are playing? '))
    game = mfu.f_create_player_list(nb_users, u_bank)
    dealer = mfu.f_create_dealer()
    nb_users_active = 0
    while q_continueplaying:
        dict_deck = d.copy()
        user_cards = []
        bet = user_bet
        mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
        q_continuedealing = True
        q_continueplaying = True
        q_onemoregame = ''
        user_cards = mfu.f_deal_1_card(dict_deck)
        dealer["users"]["dealer"]["cards"] = user_cards
        dict_deck = mfu.f_pop_deck(dict_deck, user_cards)
        for usr in game["users"]:
            mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
            print(game)
            print(dealer)
            q_continuedealing = True
            user_cards = mfu.f_dict_deck(dict_deck)
            game["users"][usr]["cards"] = user_cards
            dict_deck = mfu.f_pop_deck(dict_deck, user_cards)
            game["users"][usr]["total"] = mfu.f_cal_cur_hand(dict_deck_full, user_cards)
            print(f'\n{game["users"][usr]["name"]}\'s bank is: {game["users"][usr]["bank"]}')
            print(f'\nPlace your bets, {game["users"][usr]["name"]}')
            print(f'\n{game["users"][usr]["name"]}\'s bet is {bet}')
            game["users"][usr]["bank"] -= bet
            dealer["users"]["dealer"]["bank"] += bet
            print(f'\nNow {game["users"][usr]["name"]}\'s bank is: {game["users"][usr]["bank"]}\n')
            print(f'\n{game["users"][usr]["name"]}\'s cards are: {game["users"][usr]["cards"]} and total is {game["users"][usr]["total"]}\n')
            print(f'\nDealer cards are: {dealer["users"]["dealer"]["cards"]} and total is {dealer["users"]["dealer"]["total"]}. Dealers bank is {dealer["users"]["dealer"]["bank"]}\n')
            if game["users"][usr]["total"] == 21:
                game = mfu.f_update_player(usr, gm=game, bst=False, bj=True, bt=bet)
                dealer["users"]["dealer"]["bank"] -= bet * 2
                print(f'User won with {game["users"][usr]["total"]} Your bank is: {game["users"][usr]["bank"]}. Dealer bank is: {dealer["users"]["dealer"]["bank"]}')
            else:
                while q_continuedealing:
                    q_onemorecard = mfu.f_check_pos_or_neg(mv.DICT_ANSWERS, 'Another card')
                    if q_onemorecard.lower() in mv.DICT_ANSWERS["POSITIVE"]:
                        card = mfu.f_deal_1_card(dict_deck)
                        game["users"][usr]["cards"] += card
                        print(game["users"][usr]["cards"])
                        dict_deck = mfu.f_pop_deck(dict_deck, card)
                        game["users"][usr]["total"] = mfu.f_cal_cur_hand(dict_deck_full, game["users"][usr]["cards"])
                        print(f'You currently have {game["users"][usr]["total"]}')
                        if game["users"][usr]["total"] > 21:
                            game = mfu.f_update_player(usr, gm=game, bst=True, bj=False, bt=bet)
                            print(f'You are bust with {game["users"][usr]["total"]}. Your bank is now: {game["users"][usr]["bank"]}')
                            q_continuedealing = False
                        elif game["users"][usr]["total"] == 21:
                            game = mfu.f_update_player(usr, gm=game, bst=False, bj=True, bt=bet)
                            dealer["users"]["dealer"]["bank"] -= bet * 2
                            print(f'User won with {game["users"][usr]["total"]} Your bank is: {game["users"][usr]["bank"]}. Dealer bank is: {dealer["users"]["dealer"]["bank"]}')
                            q_continuedealing = False
                    else:
                        q_continuedealing = False
        
        # COMPUTER IS DEALING FOR ITSELF
        mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
        for usr in game["users"]:
            if game["users"][usr].get("active"):
                nb_users_active += 1
        if nb_users_active > 0:
            while (
                (dealer["users"]["dealer"]["total"] < 19 or dealer["users"]["dealer"]["total"] == 17)
                and not dealer["users"]["dealer"]["bust"]
                ):
                card = mfu.f_deal_1_card(dict_deck)
                dealer["users"]["dealer"]["cards"] += card
                print(dealer["users"]["dealer"]["cards"])
                dict_deck = mfu.f_pop_deck(dict_deck, card)
                dealer["users"]["dealer"]["total"] = mfu.f_cal_cur_hand(dict_deck_full, dealer["users"]["dealer"]["cards"])
                if dealer["users"]["dealer"]["total"] > 21:
                    dealer["users"]["dealer"]["bust"] = True
                    print(f'Computer is bust with {dealer["users"]["dealer"]["total"]}. Dealer bank now is: {dealer["users"]["dealer"]["bank"]}')
                elif dealer["users"]["dealer"]["total"] == 21:
                    dealer["users"]["dealer"]["21"] = True
                    print(f'Computer has won with {dealer["users"]["dealer"]["total"]}. Dealer bank now is: {dealer["users"]["dealer"]["bank"]}')
            
            for usr in game["users"]:
                if game["users"][usr]["active"]:
                    if dealer["users"]["dealer"]["bust"]:
                        game["users"][usr]["bank"] += bet * 2
                        dealer["users"]["dealer"]["bank"] -= bet * 2
                    else:
                        if dealer["users"]["dealer"]["total"] > game["users"][usr]["total"]:
                            print(f'Computer won with {dealer["users"]["dealer"]["total"]}, over {game["users"][usr]["name"]}\'s {game["users"][usr]["total"]}')
                        elif dealer["users"]["dealer"]["total"] < game["users"][usr]["total"]:
                            game["users"][usr]["bank"] += bet * 2
                            dealer["users"]["dealer"]["bank"] -= bet * 2
                            print(f'{game["users"][usr]["name"]} won with {game["users"][usr]["total"]} over computer\'s with {dealer["users"]["dealer"]["total"]}')
                        else:
                            game["users"][usr]["bank"] += bet
                            dealer["users"]["dealer"]["bank"] -= bet
                            print(f'{game["users"][usr]["name"]} draw with {game["users"][usr]["total"]} over computer with {dealer["users"]["dealer"]["total"]}')
                else:
                    if game["users"][usr]["bust"]:
                        print(f'{game["users"][usr]["name"]} is bust with {game["users"][usr]["total"]}.')
                    else:
                        print(f'{game["users"][usr]["name"]} won with {game["users"][usr]["total"]}.')

        print(game)
        print(dealer)
        print(f'\nFinal deck length is: {len(dict_deck)}')
        q_onemoregame = mfu.f_check_pos_or_neg(mv.DICT_ANSWERS, 'Another GAME')
        if q_onemoregame.lower() in mv.DICT_ANSWERS["NEGATIVE"]:
            q_continueplaying = False
            print('\nGame over')
            f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT)
        else:
            game = mfu.f_reinitiate_players(game)
            dealer = mfu.f_reinitiate_dealer(dealer)

f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT)
