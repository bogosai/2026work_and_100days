import pandas as pd
import os


def check_word(wo:str) -> bool:
    """check if input is a word or a phrase but only characters"""
    wo_wo_spaces = "".join(wo.split())
    print(wo_wo_spaces)
    return wo_wo_spaces.isalpha()


# os.chdir("..")
print(os.getcwd())
pandas_csv = pd.read_csv("csv/nato_phonetic_alphabet.csv")
# print(pandas_csv)

DICT_NATO_ALPH = {row.letter:row.code for (index, row) in pandas_csv.iterrows()}

print(DICT_NATO_ALPH)

CONTINUE = True
while CONTINUE:
    NEW_WORD = str(input("Enter word: "))
    LIST_NATO = []
    if len(NEW_WORD) > 0 and check_word(NEW_WORD):
        LIST_NATO = [DICT_NATO_ALPH.get(ch.upper()) for ch in NEW_WORD if ch.upper() in DICT_NATO_ALPH.keys() and not ch.upper().isspace()]
    else:
        print("is not a word")
        CONTINUE = False
    print(LIST_NATO)