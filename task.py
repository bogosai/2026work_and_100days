"""
this is 100 days programming course
"""

import os
import random
import func.variables as variables
import math



os.system('cls')
# print("Number of letters:" + str(len(input("Enter your name"))))
# print(6/3)
# print(3 * (3 + 3) / 3 - 3)

##########################################################################################
# print(89 / (1.74**2))

# print(round(5.44444444,2))

# score = 0
# height = 1.8

# print(f"your score is {score} because your height is {height}")

##########################################################################################
# bill = int(input("What is the size of the bill?"))
# tip_perc = int(input("what's the the tip?"))
# people = int(input("number of people?"))
# print(f"final sum is {round(bill * (1 + tip_perc / 100)/people,2)}")

# print("Welcome to the rollercoster")
# height = int(input("Enter the height"))
# if height >= 120:
#     print("You can")
# else: 
#     print("you cannot")

# number = int(input("give a number to check"))
# if number%2 > 0:
#     print("odd number")
# else: 
#     print("even number")
##########################################################################################

# print("Welcome to the rollercoster")
# HEIGHT = int(input("Enter the height: "))
# TOTAL_BILL = 0
# PHOTO_COST = 3
# PRINT_PHOTO = "n"
# if HEIGHT >= 120:
#     print("You can")
#     AGE = int(input("Enter age: "))
#     if AGE < 12:
#         TOTAL_BILL += 5
#         print("5$ ticket")
#     elif AGE > 18:
#         TOTAL_BILL += 7
#         print("7$ ticket")
#     else:
#         TOTAL_BILL += 12
#         print("12$ ticket")
#     PRINT_PHOTO = input("Do you want PHOTO_COST? ")
#     if PRINT_PHOTO.lower() == "n":
#         print(f"your tick cost is {TOTAL_BILL}$")
#     else:
#         TOTAL_BILL += 3
#         print(f"TOTAL_BILL ticket cost is {TOTAL_BILL}$")
# else:
#     print("you cannot")

##########################################################################################


# print("Welcome to PIZZA delivery")
# PIZZA_SIZE_OPT = ['s', 'm', 'l']
# EXTRA_PEP_OPT = ['y', 'n']
# EXTRA_CHEE_OPT = ['y', 'n']
# PIZZA_SIZE = input("Pizza size? ")
# PIZZA_Q_PEPPERONI = "n"
# PIZZA_Q_CHEESE = "n"
# PIZZA_SMA = 15
# PIZZA_MED = 20
# PIZZA_LAR = 25
# PIZZA_SMA_EXTRA_PEP_COST = 2
# PIZZA_MEDLAR_EXTRA_PEP_COST = 3
# PIZZA_EXTRA_CHEE_COST = 1
# TOTAL_COST = 0

# if PIZZA_SIZE.lower() in PIZZA_SIZE_OPT:
#     if PIZZA_SIZE.lower() == "s":
#         print(f"small {PIZZA_SMA}")
#         TOTAL_COST += PIZZA_SMA
#     elif PIZZA_SIZE.lower() == "m":
#         print(f"medium {PIZZA_MED}")
#         TOTAL_COST += PIZZA_MED
#     else:
#         print(f"large {PIZZA_LAR}")
#         TOTAL_COST += PIZZA_LAR
#     PIZZA_Q_PEPPERONI = input("Pepperoni on pizza? ")
#     if PIZZA_Q_PEPPERONI.lower() in EXTRA_PEP_OPT:
#         if PIZZA_Q_PEPPERONI.lower() == "y":
#             if PIZZA_SIZE.lower() == "s":
#                 TOTAL_COST += PIZZA_SMA_EXTRA_PEP_COST
#             else:
#                 TOTAL_COST += PIZZA_MEDLAR_EXTRA_PEP_COST
#         PIZZA_Q_CHEESE = input("Cheeze on pizza? ")
#         if PIZZA_Q_CHEESE.lower() in EXTRA_CHEE_OPT:
#             if PIZZA_Q_CHEESE.lower() == "y":
#                 TOTAL_COST += PIZZA_EXTRA_CHEE_COST
#             print(f"Total cost: {TOTAL_COST}$")
#         else:
#             print("Wrong cheeze answer. Should be like below. Start again")
#             for x in EXTRA_CHEE_OPT:
#                 print(x, end = ', ')
#     else:
#         print("Wrong pepperoni answer. Should be one of below")
#         for x in EXTRA_PEP_OPT:
#             print(x, end = ', ')
# else:
#     print("Wrong size. Should be like below")
#     for x in PIZZA_SIZE_OPT:
#         print(x, end = ', ')
##########################################################################################

# print("Welcome to the rollercoster")
# HEIGHT = int(input("Enter the height: "))
# TOTAL_BILL = 0
# PHOTO_COST = 3
# PRINT_PHOTO = "n"
# if HEIGHT >= 120:
#     print("You can")
#     AGE = int(input("Enter age: "))
#     if AGE < 12:
#         TOTAL_BILL += 5
#         print("5$ ticket")
#     elif AGE >= 12 and AGE <= 18:
#         TOTAL_BILL += 7
#         print("7$ ticket")
#     elif AGE > 18 and AGE < 45:
#         TOTAL_BILL += 12
#         print("12$ ticket")
#     elif 45 <= AGE <= 55:
#         print("FREE")
#     else:
#         TOTAL_BILL += 12
#         print("else")
#     PRINT_PHOTO = input("Do you want PHOTO_COST? ")
#     if PRINT_PHOTO.lower() == "n":
#         print(f"your tick cost is {TOTAL_BILL}$")
#     else:
#         TOTAL_BILL += 3
#         print(f"TOTAL_BILL ticket cost is {TOTAL_BILL}$")
# else:
#     print("you cannot")

##########################################################################################
# random_0_to_1 = random.random() * 10
# print(random_0_to_1)

# random_0_to_1 = random.random() * 10
# print(random_0_to_1)
##########################################################################################
# X = 0
# while X < 10:
#     num = random.randint(1,2)
#     if num%2 == 0:
#         print(f"heads {num}")
#     else:
#         print(f"tails {num}")
#     X += 1
##########################################################################################


# NAMES = ['alisa', 'alexey', 'varvara']
# i = 0
# NAMES_LENGTH = len(NAMES) - 1
# while i <= 10:
#     print(NAMES[random.randint(0, NAMES_LENGTH)])
#     i += 1

# NAMES = ['alisa', 'alexey', 'varvara']
# i = 0

# while i < 10:
#     print(random.choice(NAMES))
#     i += 1

##########################################################################################
# L = []
# L.append(variables.NAMES)
# L.append(variables.FRUITS)
# # L.append('wer')
# # print(L)
# # L = variables.NAMES + variables.FRUITS
# print(L)
# print(len(L[0]))
# for x in L:
#     print(x)

# GAME_OPT = ['1', '2', '3']
# L = variables.ROCK_PAPER_SCISSORS
# ITER = 0
# COMP_WINS = 0
# USER_WINS = 0
# EVEN_GAMES = 0
# while ITER < 10:
#     USER_INP = input('1st player. Select 1 option: 1 for Rock, 2 for Paper, 3 for scissors:' )
#     USER_CHOICE = 0
#     COMP_CHOICE = 0
#     if USER_INP in GAME_OPT:
#         USER_CHOICE = int(USER_INP) - 1
#         print(f"your choice {L[USER_CHOICE]}\n")
#         COMP_CHOICE = random.randint(0, 2)
#         print(f"computer choice {L[COMP_CHOICE]}\n")
#         if USER_CHOICE == COMP_CHOICE:
#             print("you are even")
#             EVEN_GAMES += 1
#         elif USER_CHOICE == 0 and COMP_CHOICE == 2:
#             print('You win')
#             USER_WINS += 1
#         elif USER_CHOICE == 1 and COMP_CHOICE == 0:
#             print('You win')
#             USER_WINS += 1
#         elif USER_CHOICE == 2 and COMP_CHOICE == 1:
#             print('You win')
#             USER_WINS += 1
#         else:
#             print("you Loose")
#             COMP_WINS += 1
#     ITER += 1

# if COMP_WINS > USER_WINS:
#     print(f'Computer won with {COMP_WINS} against your {USER_WINS} and {EVEN_GAMES} even games. Total {ITER}')
# elif COMP_WINS == USER_WINS:
#     print(f'Your are even with Computer {COMP_WINS}, your\'s {USER_WINS} and {EVEN_GAMES} even games. Total {ITER}')
# else:
#     print(f'You won with {USER_WINS} against computer\'s {COMP_WINS} and {EVEN_GAMES} even games. Total {ITER}')

# ITER = len(L)
# i = 0
# while i < ITER:
#     for x in L[i]:
#         print(x)
#     i += 1
# L = 'mama'
# print(L)

#LOOPS#########################################################################################

# print(f'{variables.LIST_OF_NUMBERS}')


# print(f'Total of the list is {sum(variables.LIST_OF_NUMBERS)}')
# print(f'Largest number is {max(variables.LIST_OF_NUMBERS)}')

# MAX_SCORE = 0
# for i in variables.LIST_OF_NUMBERS:
#     MAX_SCORE = max(MAX_SCORE, i)
# print(MAX_SCORE)

#LOOPS RANGE#########################################################################################

# GTOTAL = 0
# for i in range(1, 101):
#     GTOTAL += i
#     print(GTOTAL)

# print(GTOTAL)


# for i in range(1, 101):
#     if i%3 == 0 and i%5 == 0:
#         print('FizzBuzz')
#     elif i%5 == 0:
#         print('Buzz')
#     elif i%3 == 0:
#         print('Fizz')
#     else:
#         print(f'{i}')

#LOOP PASSWORD GENERATOR#########################################################################################

# PWD_TEMP = []
# PWD = ''
# NUM_CH = int(input('How many characters? '))
# NUM_NUMB = int(input('How many numbers? '))
# NUM_LALF = int(input('How many lower letters? '))
# NUM_UALF = int(input('How many upper letters? '))

# PWD_TEMP = random.sample(variables.UALF_LIST[0:NUM_UALF], len(variables.UALF_LIST[0:NUM_UALF])) + \
# random.sample(variables.CH_LIST[0:NUM_CH], len(variables.CH_LIST[0:NUM_CH])) + \
# random.sample(variables.LALF_LIST[0:NUM_LALF], len(variables.LALF_LIST[0:NUM_LALF])) + \
# random.sample(variables.NUMB_LIST[0:NUM_NUMB], len(variables.NUMB_LIST[0:NUM_NUMB]))


# for i in range(0, NUM_CH):
#     PWD_TEMP += random.choice(variables.CH_LIST)
# for i in range(0, NUM_UALF):
#     PWD_TEMP += random.choice(variables.UALF_LIST)
# for i in range(0, NUM_LALF):
#     PWD_TEMP += random.choice(variables.LALF_LIST)
# for i in range(0, NUM_NUMB):
#     PWD_TEMP += random.choice(variables.NUMB_LIST)

# random.shuffle(PWD_TEMP)
# for ch in PWD_TEMP:
#      PWD += ch

# print(PWD)



#test dict#########################################################################################

# d = {
#     "a":[1, 2],
#     "b":[3, 4],
# }


# print(d.get("a")[1])

print(math.ceil(2.35))