"""
this is 100 days programming course
"""

import os
import random as rm
import func.variables as mv
import myfunc as mfu


# print(mfu.greet_with('Alexey','Madrid'))

# print(mfu.greet_with(location='Madrid',name = 'Alexey'))

# print(mfu.calculate_love_score('Miguel Angel','Belen'))

shift = -5
text = 'apple'
print(mfu.encrypt(text, shift))

print(mfu.decrypt(mfu.encrypt(text, shift), shift))
