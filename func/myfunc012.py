"""number guessing game"""

import os
import random as rm
import func.myfunc012 as mfu
import func.var012 as mv


def f_check_pos_or_neg(di:str, que:str) -> str:
    """check whether answer is yes or not"""
    final_answer = input(f'\n{que} ')
    while (final_answer.lower() not in di["POSITIVE"]
           and final_answer.lower() not in di["NEGATIVE"]
           ):
        final_answer = input(f'\n{que}? ')
    return bool(final_answer in di["POSITIVE"])

def f_game_banner(ban:str) -> str:
    """print banner"""
    os.system('cls')
    return f'\n{ban}\n Welcome to number guessing game'

def msg(msgs:dict, v:str) -> str:
    """print message"""
    return f'\n{msgs.get(v)}'

def f_check_guess(g:int,n:int) -> str:
    """check the number guessed against the number secret"""
    feedb = ''
    if g == n:
        feedb = "v"
    elif g > n:
        if g - n <= 5:
            feedb = "hcl"
        else:
            feedb = "hi"
    else:
        if n - g <= 5:
            feedb = "lcl"
        else:
            feedb = "low"
    return feedb


def f_check_number(dlvl:dict, ms:dict, bn:str) -> str:
    """guessing game"""
    num_2_guess = rm.randint(10, 50)
    i = 0
    guesses_list = []
    print(mfu.f_game_banner(bn))
    print(f'\nnumber to guess is {num_2_guess}')
    attempts = dlvl.get(input('Difficulty level (Easy) or (Hard): ').lower())
    guess = 0
    feedback = ''
    while i < attempts or guess != num_2_guess:
        result = ""
        print(mfu.f_game_banner(bn))
        print(f'\nnumber to guess is {num_2_guess}')
        print(f'\nAttempt number: {i + 1}')
        if i > 0:
            print(f'{feedback}')
            print(f'\nAll your previous guesses: {guesses_list}')
        guess = int(input('\nGuess a number: '))
        guesses_list.append(guess)
        result = f_check_guess(guess, num_2_guess)
        if result == "v":
            return mfu.msg(ms, result)
        feedback = mfu.msg(ms, result)
        i += 1
        if i == attempts:
            return mfu.msg(ms, "lost")
