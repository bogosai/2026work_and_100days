# new_list = [n for n in range(2, 9, 2)]
# print(new_list)



# LIST_NAMES = ["alexey", "alisa", "varvara"]

# LIST_NAMES_CAPS = [i.upper() for i in LIST_NAMES]

# print(LIST_NAMES_CAPS)

# numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
# squared_numbers = [i**2 for i in numbers]
# print(squared_numbers)


# list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
# numbers = [int(i) for i in list_of_strings]
# result = [i for i in numbers if i%2==0]
# print(result)


with open("file1.txt", "r") as f1:
    cont1 = f1.readlines()
    list_cont1 = [int(i.strip()) for i in cont1]



with open("file2.txt", "r") as f2:
    cont2 = f2.readlines()
    list_cont2 = [int(i.strip()) for i in cont2]

result = set(list_cont1) & set(list_cont2)
print(result)
result = [i for i in list_cont1 if i in list_cont2]
print(result)



print(list_cont1)
print(list_cont2)


# result = 

# print(result)