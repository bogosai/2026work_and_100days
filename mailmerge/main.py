#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

import os
import locale
import random as rm

print(os.getcwd())
# print(os.environ)
# print(os.listdir(os.getcwd()))
# print(locale.getencoding())


with open("./mailmerge/Input/Names/invited_names.txt", "r", encoding="cp1252") as fnames:
    names = fnames.readlines()

with open("./mailmerge/Input/Letters/starting_letter.txt", "r", encoding="cp1252") as fnames:
    tmpl_letter = fnames.readlines()

for n in names:
    file_name = n.strip() + "_" + str(rm.randint(1, 1000)) + ".txt"
    with open(f"./mailmerge/Output/ReadyToSend/{file_name}", "w+", encoding="cp1252") as f:
        for _ in tmpl_letter:
            f.write(_.replace("[name]", n.strip()))
