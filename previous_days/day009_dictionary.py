"""
this is 100 days programming course
"""

import os
import random as rm
import func.variables as mv
import myfunc as mfu

os.system('cls')
# student_grades = {}

# for key, value in mv.student_scores.items():
#     if 91 <= value <= 100:
#         student_grades[key] = 'Outstanding'
#     elif 81 <= value <= 90:
#         student_grades[key] = 'Exceeds Expectations'
#     elif 71 <= value <= 80:
#         student_grades[key] = 'Acceptable'
#     else:
#         student_grades[key] = 'Fail'

# print(student_grades)

# print(mv.travel_log["France"][1])

# print(mv.nested_list[2][1])

# print(mv.travel_log2["Germany"]["cities_visited"][2])

BIDDER = ''
BID = 0
AUCTION_DICT = {}
CONTINUE_BID = True
CONTINUE_Q = ''
WINNER = ''

while CONTINUE_BID:
    BIDDER = str(input('What\'s your name? '))
    BID = int(input('How much? $'))
    AUCTION_DICT[BIDDER] = BID
    CONTINUE_Q = str(input('Anyone else wants to bid? ').lower())
    if CONTINUE_Q in ('n', 'no', '0'):
        CONTINUE_BID = False
    else:
        os.system('cls')

os.system('cls')

print(mfu.find_highest_bidder(AUCTION_DICT))
