
import random
import string
import myfunc as mfu





MY_FAVOURITE_NUMBER = 3.14
NAMES = ['alisa', 'alexey', 'varvara']
FRUITS = ['manzanos', 'naranjas', 'mango', 'pear', 'peach']
ROCK = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

PAPER = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

SCISSORS = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
ROCK_PAPER_SCISSORS = [ROCK, PAPER, SCISSORS]

LIST_LENGTH = 10
LIST_OF_NUMBERS = []
i = 0
while i < LIST_LENGTH:
    LIST_OF_NUMBERS.append(random.randint(1, 300))
    i += 1

LALF_LIST = list(string.ascii_lowercase)
UALF_LIST = list(string.ascii_uppercase)
NUMB_LIST = list(str(i) for i in range(1,10))
CH_LIST = ['!','#','$','%','&','(',')','*','+']

word_list = ["aardvark", "baboon", "camel", "claustraphobia", "bamboozle", "gobbledygook",
"pickle","wobble","razzmatazz","nincompoop","flibbertigibbet","doodad","thingamajig",
"hullabaloo","kerfuffle","doodle","doohickey","kumquat","platypus","lollygag","gibberish",
"snickerdoodle","hootenanny","fiddle-faddle","whoopsie","bananas","squiggle","mumbo jumbo","zany",
"hiccup","yodel","shenanigans","boondoggle","blubber"]


AHORCADO = [

'''
  +---+
  |   |
      |     
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
  |   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
  |   |
   \  |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
  |   |
 / \  |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
  |\  |
 / \  |
      |
=========
''',
'''
  +---+
  |   |
  O   |     
 /|\  |
 / \  |
      |
=========
'''
]

colors = {
    "apple":"red",
    "peer":"green",
    "":""
}

student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

travel_log = {
    "France":["Paris", "Lille", "Dijon"],
    "Germany":["Stuttgart", "Berlin"]
}

nested_list = ["A", "B", ["C", "D"]]

travel_log2 = {
    "France": {
        "cities_visited": ["Paris", "Lille", "Dijon"],
        "total_visits": 12        
    },
    "Germany":{
        "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
        "total_visits": 5
    }
}

mathops = {"+": mfu.add, "-": mfu.substruct, "*": mfu.multiply, "/": mfu.divide}

CALC_LOGO = """
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""

DICT_ANSWERS = {
    "NEGATIVE": [0,"no", "n", "nope", "nah"], 
    "POSITIVE":[1, "y", "yes", "yeap", "sure", "go ahead"]
    }
