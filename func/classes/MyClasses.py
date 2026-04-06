# class Question:
#     def __init__(self, question, answer):
#         self.question = question
#         self.answer = answer

import os

class CoffeeMachine:
    """New coffee machine"""

    CURRENCY = "$"

    COIN_VALUES = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickles": 0.05,
        "pennies": 0.01
    }

    COFFEE_MACHINE_RESOURCES = {
        "water": 50000,
        "milk": 1000,
        "coffee": 2000,
        "sugar": 1000
    }

    def __init__(self, name, water, milk, coffee, sugar, cost):
        """initiate the class"""
        self.menu = {
            "drinks": {name:{"water":water, "milk": milk, "coffee": coffee, "sugar": sugar, "cost": cost}},
            "options": ["off", "report", "new recepie", "update recepie", "update cost", "refill"],
            "resources": {
                "water": 50000,
                "milk": 1000,
                "coffee": 2000,
                "sugar": 1000
            },
            "resource_cost": {
                "water": {"qty": 100,
                          "cost": 0.1},
                "milk": {"qty": 100,
                         "cost": 0.2},
                "coffee": {"qty": 100,
                           "cost": 0.2},
                "sugar": {"qty": 100,
                          "cost": 0.2}
            }
        }
        self.profit = 0
        self.drinks = 0
        self.number_refills = 0
        self.number_of_coins = {
            "quarters": 20,
            "dimes": 20,
            "nickles": 20,
            "pennies": 20
        }
        
    def insert_new_drink_recipe(self,name, water, milk, coffee, sugar, cost) -> None:
        """add new question"""
        if name not in self.menu["drinks"]:
            self.menu["drinks"][name] = {}
            self.menu["drinks"][name]["water"] = water
            self.menu["drinks"][name]["milk"] = milk
            self.menu["drinks"][name]["coffee"] = coffee
            self.menu["drinks"][name]["sugar"] = sugar
            self.menu["drinks"][name]["cost"] = cost
            print(f"New {self.menu["drinks"][name]} drink created.")
        else:
            print("This drink already exists. Use \'update recepie\' command to update recepie for existing drink.")

    def update_drink_recipe(self,name, water, milk, coffee, sugar) -> None:
        """update existing drink"""
        self.menu["drinks"][name]["water"] = water
        self.menu["drinks"][name]["milk"] = milk
        self.menu["drinks"][name]["coffee"] = coffee
        self.menu["drinks"][name]["sugar"] = sugar
        print(f"{name.title()} recepie updated.")

    def update_cost(self, drnk:str, cost:float) -> None:
        """update cost for existing drink"""
        if drnk in self.menu["drinks"]:
            self.menu["drinks"][drnk]["coffee"] = cost
            print(f"Cost of {drnk} updated to {cost}.")
        else:
            print(f'{drnk.title()} doesn\'t exist')

    def check_drink_exists(self, drnk:str) -> bool:
        """check if drink exists"""
        if drnk in self.menu["drinks"]:
            return True
        return False

    def check_option_exists(self, option:str) -> bool:
        """check if option exists"""
        if option in self.menu["options"]:
            return True
        return False

    def check_resources(self, drnk:str) -> bool:
        """check if resources are sufficient for a drink"""        
        for ingr in self.menu["drinks"][drnk]:
            if ingr != "cost":
                if self.menu["resources"][ingr] < self.menu["drinks"][drnk][ingr]:
                    print(f'Insuficient {ingr}.')
                    return False
        print(f"\nEnough resources. Proceeding with {drnk} payment.")
        return True

    def update_refill_resources(self) -> None:
        """refill the the insufficient resources"""
        delta = 0
        mny = 0
        for ingr in self.menu["resources"]:
            delta = self.COFFEE_MACHINE_RESOURCES[ingr] - self.menu["resources"][ingr]
            if delta > 0:
                print(f'{ingr.title()} refilled.')
                self.menu["resources"][ingr] += delta
                mny += round(self.menu["resource_cost"][ingr].get("cost") * delta / self.menu["resource_cost"][ingr].get("qty"), 2)
        self.update_coins_4_change(mny)
        self.update_profit(False, mny)
        print("Resources refilled!")
        self.number_refills += 1

    def update_res_serve_order(self, drnk:str) -> None:
        """update resources and serve drinks"""
        self.menu["resources"]["water"] -= self.menu["drinks"][drnk]["water"]
        self.menu["resources"]["milk"] -= self.menu["drinks"][drnk]["milk"]
        self.menu["resources"]["coffee"] -= self.menu["drinks"][drnk]["coffee"]
        self.menu["resources"]["sugar"] -= self.menu["drinks"][drnk]["sugar"]
        print(f"\nEnjoy your {drnk}!")
        self.drinks += 1

    def update_profit(self, add:bool, mny:float) -> None:
        """update profit"""
        if add:
            self.profit += round(mny, 2)
        else:
            self.profit -= round(mny, 2)
        self.profit = round(self.profit, 2)
        print(f"Total coffee machine profit is {self.profit}")

    def update_make_payment(self, drnk:str) -> bool:
        """make payment if sufficient funds provided"""
        print(f"\nThe cost of {drnk} is {self.menu["drinks"][drnk].get("cost")}")
        total = round(self.collect_coins(), 2)
        print(f"Total received from client is {total}.")
        if total < self.menu["drinks"][drnk].get("cost"):
            print(f"\n{total} is not enough, please remove money.")
            return False
        if total > self.menu["drinks"][drnk].get("cost"):
            change = round(abs(self.menu["drinks"][drnk].get("cost") - total), 2)
            print(f"Your change is {change}.")
            self.update_coins_4_change(change)
        self.update_profit(True, self.menu["drinks"][drnk].get("cost"))
        return True
    
    def update_coins_4_change(self, chng) -> None:
        """calculate and update coins for change"""
        change = chng
        while change != 0 and change >= 0:
            for val in self.number_of_coins:
                if round(change//self.COIN_VALUES.get(val), 2) >= 1:
                    number_of_coins = change//self.COIN_VALUES.get(val)
                    change -= round(number_of_coins * self.COIN_VALUES.get(val), 2)
                    change = round(change, 2)
                    self.number_of_coins[val] -= number_of_coins

    def collect_coins(self) -> float:
        """collect coins"""
        total = 0
        for val in self.COIN_VALUES:
            number_coins = int(input(f'How many {val}: '))
            total += number_coins * self.COIN_VALUES.get(val)
            self.number_of_coins[val] += number_coins
        return total

    def list_concat_drinks(self) -> str:
        """concatenate drinks for prompt line"""
        menu = ''
        for item in self.menu["drinks"]:
            menu += item + '/'
        return menu

    def print_resources(self) -> None:
        """print remaining resources in the coffee machine"""
        for res in self.menu["resources"]:
            print(f"For {res} queda {self.menu["resources"].get(res)}")
        print(f"Coffee machine balance is {self.profit}.")
        print(f"Number of drinks prepared is {self.drinks}.")
        print(f"Number of refills {self.number_refills}.")
        for coi in self.number_of_coins:
            print(f"Number of {coi} is: {self.number_of_coins.get(coi)}.")
    
    def update_initial_drinks_upload(self, dict_drnks:dict) -> None:
        """upload initial list of drinks"""




os.system("cls")
s = CoffeeMachine("latte", 200, 150, 24, 5, 2.5)
print(s.menu)
s.insert_new_drink_recipe("cappuccino", 250, 50, 24, 5, 3.0)
s.insert_new_drink_recipe("espresso", 50, 0, 18, 0, 1.5)
print(s.menu)
drinks_4_prompt_line = s.list_concat_drinks()

continue_brewing = True
while continue_brewing:
    opt = str(input(f"What would you like {drinks_4_prompt_line}: "))

    if s.check_drink_exists(opt):
        if s.check_resources(opt):
            if s.update_make_payment(opt):
                s.update_res_serve_order(opt)
    elif s.check_option_exists(opt):
        if opt == "off":
            continue_brewing = False
        elif opt == "report":
            s.print_resources()
        elif opt == "refill":
            s.update_refill_resources()
    else:
        print(f"\nNo such option \'{opt}\'.")
