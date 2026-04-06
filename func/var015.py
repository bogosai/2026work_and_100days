"""variables for the project"""


GAME_BANNER ="""
  ____ ___  _____ _____ _____ _____        
 / ___/ _ \|  ___|  ___| ____| ____|       
| |  | | | | |_  | |_  |  _| |  _|         
| |__| |_| |  _| |  _| | |___| |___        
 \____\___/|_|  _|_| _ |_____|_____| _____ 
|  \/  |  / \  / ___| | | |_ _| \ | | ____|
| |\/| | / _ \| |   | |_| || ||  \| |  _|  
| |  | |/ ___ \ |___|  _  || || |\  | |___ 
|_|  |_/_/   \_\____|_| |_|___|_| \_|_____|
"""

DICT_ANSWERS_N_Y = {
    "NEGATIVE": [0,"no", "n", "nope", "nah"], 
    "POSITIVE":[1, "y", "yes", "yeap", "sure", "go ahead", "why not"]
    }

DICT_ANSWERS_OPTIONS = {
    "drinks":["espresso", "latte", "cappuccino"],
    "actions": ["report", "refill", "off"]
    }

DICT_COFFEE_DRINKS = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

DICT_MACHINE_RES = {
    "water": {"capacity": 300,
              "cost": 0.3,
              "status": True},
    "milk": {"capacity": 200,
              "cost": 0.5,
              "status": True},
    "coffee": {"capacity": 100,
              "cost": 0.7,
              "status": True},
}



DICT_MONEY_CONV = {
    "quarter": 0.25,
    "dime": 0.10,
    "nickel": 0.05,
    "penny": 0.01
}
