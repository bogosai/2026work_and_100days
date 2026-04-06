# import random as rn

# list_names = []
# with open("boys_names.txt", "r") as f:
#     cont = f.readlines()
#     list_boys = [i.strip() for i in cont]

# dict_boys_marks = {name:rn.randint(1, 100) for name in list_boys}
# dict_boys_passed = {key:value for key, value in dict_boys_marks.items() if value >= 50}

# print(dict_boys_passed)

# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# list_sentence = sentence.split(" ")
# result = {i:len(i) for i in sentence.split(" ")}
# print(result)


weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}

weather_f = {key:(value * 9/5) + 32 for key, value in weather_c.items()}

print(weather_f)