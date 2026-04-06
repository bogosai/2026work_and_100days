import math as m
import os
import random as rm
import func.var014 as mv
import func.func014 as mfu

os.system('cls')

PARTICIPANTS = mv.DICT_PARTICIPANTS
BANNER = mv.BANNER_HIGHER_LOWER
VS = mv.VERSUS
CONTINUE_PLAYING_BOOL = True
game = mfu.f_generate_game_dict()
COUNT_GAMES = 0

while CONTINUE_PLAYING_BOOL:
    os.system('cls')
    print(mfu.f_game_banner(BANNER))
    game = mfu.f_generate_game(game, mfu.f_choose_2_partipants(PARTICIPANTS), COUNT_GAMES)
    print(f'\n{game}')
    if COUNT_GAMES > 0:
        print(game["games"][COUNT_GAMES - 1]["result_message"])
    print(f'\nCompare A: {game["games"][COUNT_GAMES]["participants"][0].get("name")}, a {game["games"][COUNT_GAMES]["participants"][0].get("description")}, from {game["games"][COUNT_GAMES]["participants"][0].get("country")}.')
    print(mfu.f_game_banner(VS))
    print(f'\nCompare A: {game["games"][COUNT_GAMES]["participants"][1].get("name")}, a {game["games"][COUNT_GAMES]["participants"][1].get("description")}, from {game["games"][COUNT_GAMES]["participants"][1].get("country")}.')
    game = mfu.f_identify_winner(game, COUNT_GAMES)
    COUNT_GAMES += 1
    game["COUNT_GAMES"] = COUNT_GAMES
