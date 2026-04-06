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
    game["dict_deck_full"] = d
    q_continueplaying = True
    mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
    nb_users = int(input('How many users are playing? '))
    game = mfu.f_create_player_list(nb_users, user_bank, game, d)
    print(game)
    while q_continueplaying:
        bet = user_bet
        mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
        q_continuedealing = True
        q_continueplaying = True
        q_onemoregame = ''
        game = mfu.f_deal_cards(game, 'dealer', 1)
        for usr in game["users"]:
            mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
            print(game)
            q_continuedealing = True
            game = mfu.f_deal_cards(game, usr, 2)
            print(f'\n{game["users"][usr]["name"]}\'s bank is: {game["users"][usr]["bank"]}')
            print(f'\nPlace your bets, {game["users"][usr]["name"]}')
            print(f'\n{game["users"][usr]["name"]}\'s bet is {bet}')
            game["users"][usr]["bank"] -= bet
            game["dealer"]["bank"] += bet
            print(f'\nNow {game["users"][usr]["name"]}\'s bank is: {game["users"][usr]["bank"]}\n')
            print(f'\n{game["users"][usr]["name"]}\'s cards are: {game["users"][usr]["cards"]} and total is {game["users"][usr]["total"]}\n')
            print(f'\nDealer cards are: {game["dealer"]["cards"]} and total is {game["dealer"]["total"]}. Dealers bank is {game["dealer"]["bank"]}\n')
            if game["users"][usr]["total"] == 21:
                game = mfu.f_update_player(usr, gm=game, bst=False, bj=True, bt=bet * 2)
                print(f'User won with {game["users"][usr]["total"]} Your bank is: {game["users"][usr]["bank"]}. Dealer bank is: {game["dealer"]["bank"]}')
            else:
                while q_continuedealing:
                    q_onemorecard = mfu.f_check_pos_or_neg(mv.DICT_ANSWERS, 'Another card')
                    if q_onemorecard.lower() in mv.DICT_ANSWERS["POSITIVE"]:
                        game = mfu.f_deal_cards(game, usr, 1)
                        print(game["users"][usr]["cards"])
                        print(f'You currently have {game["users"][usr]["total"]}')
                        if game["users"][usr]["total"] > 21:
                            game = mfu.f_update_player(usr, gm=game, bst=True, bj=False, bt=0)
                            print(f'You are bust with {game["users"][usr]["total"]}. Your bank is now: {game["users"][usr]["bank"]}')
                            q_continuedealing = False
                        elif game["users"][usr]["total"] == 21:
                            game = mfu.f_update_player(usr, gm=game, bst=False, bj=True, bt=bet * 2)
                            print(f'User won with {game["users"][usr]["total"]} Your bank is: {game["users"][usr]["bank"]}. Dealer bank is: {game["dealer"]["bank"]}')
                            q_continuedealing = False
                    else:
                        q_continuedealing = False
        
        # COMPUTER IS DEALING FOR ITSELF
        mfu.f_game_start_banner(mv.BLACKJACK_LOGO)
        for usr in game["users"]:
            if game["users"][usr].get("active"):
                game["nb_users_active"] += 1
        if game["nb_users_active"] > 0:
            while (
                (game["dealer"]["total"] < 19 or game["dealer"]["total"] == 17)
                and not game["dealer"]["bust"]
                ):
                game = mfu.f_deal_cards(game, 'dealer', 1)
                print(game["dealer"]["cards"])
                if game["dealer"]["total"] > 21:
                    game["dealer"]["bust"] = True
                    print(f'Computer is bust with {game["dealer"]["total"]}. Dealer bank now is: {game["dealer"]["bank"]}')
                elif game["dealer"]["total"] == 21:
                    game["dealer"]["21"] = True
                    print(f'Computer has won with {game["dealer"]["total"]}. Dealer bank now is: {game["dealer"]["bank"]}')
            
            for usr in game["users"]:
                if game["users"][usr]["active"]:
                    if game["dealer"]["bust"]:
                        game = mfu.f_update_player(usr, gm=game, bst=False, bj=False, bt=bet * 2)
                    else:
                        if game["dealer"]["total"] > game["users"][usr]["total"]:
                            print(f'Computer won with {game["dealer"]["total"]}, over {game["users"][usr]["name"]}\'s {game["users"][usr]["total"]}')
                        elif game["dealer"]["total"] < game["users"][usr]["total"]:
                            game = mfu.f_update_player(usr, gm=game, bst=False, bj=False, bt=bet * 2)
                            print(f'{game["users"][usr]["name"]} won with {game["users"][usr]["total"]} over computer\'s with {game["dealer"]["total"]}')
                        else:
                            game = mfu.f_update_player(usr, gm=game, bst=False, bj=False, bt=bet)
                            print(f'{game["users"][usr]["name"]} draw with {game["users"][usr]["total"]} over computer with {game["dealer"]["total"]}')
                else:
                    if game["users"][usr]["bust"]:
                        print(f'{game["users"][usr]["name"]} is bust with {game["users"][usr]["total"]}.')
                    else:
                        print(f'{game["users"][usr]["name"]} won with {game["users"][usr]["total"]}.')

        print(game)
        print(f'\nFinal deck length is: {len(game.get("game_deck"))}')
        q_onemoregame = mfu.f_check_pos_or_neg(mv.DICT_ANSWERS, 'Another GAME')
        if q_onemoregame.lower() in mv.DICT_ANSWERS["NEGATIVE"]:
            q_continueplaying = False
            print('\nGame over')
            f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT)
        else:
            game = mfu.f_reinitiate_players(game)

f_back_jack(mv.DECK_CARDS, USER_BANK, USER_BET_LIMIT)
