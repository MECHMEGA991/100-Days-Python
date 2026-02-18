from random import randint

dice=[1,2,3,4,5,6]

dice_num=randint(1,6) # It never prin 1 because lb is starting from 1 not 0
# It also include 6 when we use randint so it shows out of bound
print(dice_num)
# dice_num=randint(0,5)
print(dice[dice_num])