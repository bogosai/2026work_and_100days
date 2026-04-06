"""
this is 100 days programming course
"""

import os
import func.variables as mv

def life_in_weeks(age:int)->int:
    """how weeks left to live"""
    return (90 - age) * 52

def greet_with(name:str, location:str)->str:
    """say hello and mention a location"""
    return f'Hi {name} from {location}!'

def calculate_love_score(name1:str, name2:str)->int:
    """calculate how in love you are"""
    name = name1 + name2
    name_list = []
    true_list = []
    love_list = []
    true_cnt = 0
    love_cnt = 0
    for CH in 'true':
        true_list.append(CH)
    for CH in 'love':
        love_list.append(CH)
    for CH in name:
        name_list.append(CH)
    for CH in name_list:
        for LT in true_list:
            if CH.lower() == LT:
                true_cnt += 1
        for LT in love_list:
            if CH.lower() == LT:
                love_cnt += 1    
    return true_cnt * 10 + love_cnt

def encrypt(original_text:str, shift:int)->str:
    """encrypt with alph offest"""
    txt = ''
    sft = 0
    txt = original_text
    sft = shift
    txt_enc_list = []
    txt_enc = ''
    for CH in txt:
        txt_enc_list.append(ord(CH) + sft)
    for CH in txt_enc_list:
        txt_enc += chr(int(CH))
    # print(f'{txt}')
    # print(f'{txt_enc}')
    return txt_enc

def decrypt(func, shift:int) -> str:
    """decrypt with alph offest"""
    sft = 0
    txt = func
    sft = shift
    txt_enc_list = []
    txt_enc = ''
    for CH in txt:
        txt_enc_list.append(ord(CH) - sft)
    for CH in txt_enc_list:
        txt_enc += chr(int(CH))
    # print(f'{txt}')
    return txt_enc

def find_highest_bidder(auct:dict) -> str:
    """find the best bidder"""
    BID = 0
    WINNER = ''
    for key, value in auct.items():
        if BID < value:
            BID = value
            WINNER = key
    return WINNER

def format_name(lname: str, fname: str) -> str:
    """converts last name and first name to full name"""
    full_name = f"{lname.title()}, {fname.title()}"
    return full_name

def is_leap_year(year: int) -> bool:
    # Write your code here.
    # Don't change the function name.
    """checking if the year is a leap year"""
    if year%4 == 0:
        if year%100 == 0:
            return bool(year%400 == 0)
        else:
            return True
    else:
        return False

def add(n1: float, n2: float)->float:
    """add numbers"""
    return n1 + n2

def substruct(n1: float, n2: float)->float:
    """substruct numbers"""
    return n1 - n2

def divide(n1: float, n2: float)->float:
    """divide numbers"""
    return n1 / n2

def multiply(n1: float, n2: float)->float:
    """multiply numbers"""
    return n1 * n2

def calculator():
    """calculator"""
    os.system('cls')
    print(mv.CALC_LOGO)
    num_1 = float(input('Input first number: '))
    num_1 = 0
    num_2 = 0
    m_oper = ''
    continue_calc = True
    while continue_calc:
        os.system('cls')
        print(mv.CALC_LOGO)
        m_oper = ''
        print('\nWhich operation will you perform. Select among: ')

        for key in mv.mathops:
            print(key)

        while m_oper not in mv.mathops:
            m_oper = input('\nWhich math operation would you like to perform: ')

        num_2 = float(input('\nInput second number:'))

        result = mv.mathops[m_oper](num_1, num_2)
        print(f'\nResult is {num_1} {m_oper} {num_2} = {result}')
        q_continue = input(f'\nDo you want to continue with {result}? ')

        if q_continue.lower() in mv.DICT_ANSWERS["POSITIVE"]:
            continue_calc = True
            os.system('cls')
            num_1 = result
        else:
            continue_calc = False
            calculator()
    os.system('cls')
    print(f'{mv.CALC_LOGO}\n')
    print(f'\nFinal results is: {num_1}\n\n\n')