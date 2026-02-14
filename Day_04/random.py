import random
import my_module
# from Day_04.my_module import fav_no

# rand =random.randint(1,10) 10 is included
# print(rand)
# print(my_module.fav_no)
# print(fav_no)

# Random Float value without return values

float=random.random() *10  #0<=x<10
print(float)

# Uniform Return  Range based
random_float=random.uniform(1,10) # 1.0 to 9.0

print(random_float)

rand=random.randint(1,2)
print(rand)
if(rand==1):
    print("Heads")
else:
    print("Tails")

