import math as m
import os
import random as rm
import func.var012 as mv
import func.myfunc012 as mfu

os.system('cls')

###### CHECK PRIME #####################
# def is_prime(num:int)->bool:
#     """check if the number is prime"""
#     if num == 1 or (num%3==0 and num != 3) or (num%2 == 0 and num != 2) or (num%5==0 and num != 5):
#         return False
#     else:
#         return True

# mx = 10
# i = 0
# while i < mx:
#     print(is_prime(int(input('give a number: '))))
#     i += 1

###### NUMBER GUESSING GAME #####################

# os.system('cls')
# DIFF_LVL = mv.DIFF
# MESSAGES = mv.MSG
# ANSWERS = mv.DICT_ANSWERS
# BANNER = mv.GUESS_NUM_BANNER

# print(mfu.f_game_banner(BANNER))
# continueplaying = mfu.f_check_pos_or_neg(ANSWERS, "Do you want to play? ")
# while continueplaying:
#     print(mfu.f_check_number(DIFF_LVL, MESSAGES, BANNER))
#     continueplaying = mfu.f_check_pos_or_neg(ANSWERS, "One more game? ")

###### catching exceptions #####################

# os.system('cls')
# try:
#     num = int(input('Enter a number: '))
# except ValueError:
#     print("It is not a number. Try again")
#     num = int(input('Enter a number: '))

###### debugging #####################

# def odd_or_even(number):
#     if number % 2 == 0:
#         return "This is an even number."
#     else:
#         return "This is an odd number."

# def is_leap(year):
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#         return False

def fizz_buzz(target):
    for number in range(1, target + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)



while True:
    fizz_buzz(int(input('Enter number ')))
