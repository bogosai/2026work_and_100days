"""
this is 100 days programming course
"""

import os
import random
import func.variables as variables

os.system('cls')

WORD = random.choice(variables.word_list)
###STRING ONLY option######################################################
# GUESS_WORK = ''
# GUESS_WORK2 = ''
# ATTEMPTS = 0
# WORD_LEN = len(WORD)
# print(f'\n{WORD}\n')
# print('_' * len(WORD))
# print(f'\n word length is: {WORD_LEN}')
# i = 0
# GAME_OVER = False
# while ATTEMPTS < WORD_LEN:
#     GUESS = input('\nGuess a letter: ').lower()
#     if ATTEMPTS == 0:
#         i = 0
#         for CH in WORD:
#             if CH == GUESS:
#                 GUESS_WORK += CH
#             else:
#                 GUESS_WORK += '_'
#             i += 1
#         print(f'\n{GUESS_WORK}')
#     elif ATTEMPTS%2 == 0:
#         i = 0
#         for CH in WORD:
#             if CH == GUESS:
#                 GUESS_WORK += CH
#             else:
#                 if GUESS_WORK2[i] != '_':
#                     GUESS_WORK += GUESS_WORK2[i]
#                 else:
#                     GUESS_WORK += '_'
#             i += 1
#         GUESS_WORK2 = ''
#         print(f'\n{GUESS_WORK}')
#     else:
#         i = 0
#         for CH in WORD:
#             if CH == GUESS:
#                 GUESS_WORK2 += CH
#             else:
#                 if GUESS_WORK[i] != '_':
#                     GUESS_WORK2 += GUESS_WORK[i]
#                 else:
#                     GUESS_WORK2 += '_'
#             i += 1
#         GUESS_WORK = ''
#         print(f'\n{GUESS_WORK2}')
#     print(f'attempt No: {ATTEMPTS + 1}')
#     if WORD in (GUESS_WORK, GUESS_WORK2):
#         print(f'You won after {ATTEMPTS} attempts!')
#         break
#     ATTEMPTS += 1
# if WORD not in (GUESS_WORK, GUESS_WORK2):
#     print(f'You lost after {ATTEMPTS} attempts :(')

WORD_LIST = []
GUESS_LIST = []


for CH in WORD:
    WORD_LIST.append(CH)
    GUESS_LIST.append('_')

for CH in WORD_LIST:
    print(CH, end = '')
print('\n')
for CH in GUESS_LIST:
    print(CH, end = '')
AHORCADO_LIST_LEN = len(variables.AHORCADO)
print(f'\n\nyou have {AHORCADO_LIST_LEN} attempts')
ATTEMPTS = 1
GAME_OVER = False
SUC_LOOP_NUM = 0
MIST_NUM = 0
while not GAME_OVER:
    GUESS = input('\nGuess a letter: ').lower()
    i = 0
    for CH in WORD_LIST:
        if WORD_LIST[i] == GUESS:
            GUESS_LIST[i] = GUESS
            SUC_LOOP_NUM += 1
        i += 1
    if SUC_LOOP_NUM == 0:
        MIST_NUM += 1
    SUC_LOOP_NUM = 0
    print(f'\n attempt = {ATTEMPTS}')
    ATTEMPTS += 1    
    for CH in GUESS_LIST:
        print(CH, end = '')
    if MIST_NUM > 0:
        os.system('cls')
        print(f'\n\nnumber of mistakes = {MIST_NUM}')
        print(f'\n{variables.AHORCADO[MIST_NUM - 1]}')
    if WORD_LIST == GUESS_LIST:
        GAME_OVER = True
        os.system('cls')
        print('\nyou won!')
        print(f'\nthe word was \'{WORD}\'\n')
        print(f'\nnumber of mistakes = {MIST_NUM}\n\n')        
    if AHORCADO_LIST_LEN == MIST_NUM:
        GAME_OVER = True
        os.system('cls')
        print('\n\nyou lost :(')
        print(f'\nnumber of mistakes = {MIST_NUM}')
        print(f'\nthe word was \'{WORD}\'\n')
        print('\nYour results is: \n\n')
        for CH in GUESS_LIST:
            print(CH, end = '')
        print(f'\n\n{variables.AHORCADO[MIST_NUM - 1]}')
        break
