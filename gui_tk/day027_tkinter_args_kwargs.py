
"""testing agrs kwargs"""

# def add(*components) -> float:
#     """suming up arguments"""
#     tot = 0
#     for comp in components:
#         tot += comp
#     return tot


# print(add(1, 2, 3))
# print(add(1, 2, 3, 4, 5))

# print(add(1, 2, 3))
# print(add(1, 2, 3, 4, 5))


# def add(**components) -> float:
#     """suming up arguments"""
#     return components
# name=""
# lname=""
# print(add(name="t", lname="p"))


def add(*items) -> float:
    """adds any number of parameters"""
    tot = 0
    for i in items:
        tot += i
    print(tot)

add(1, 2, 3, 4, 5, 6)
