# Python has no block space like in c++,java

level=5

enemy=['Skeleton','Alian','Monster']
#
#
# if level<10:
#     new_enemy=enemy[0]
# 
# print(new_enemy) # It is valid and print Skeleton because python has no block space so new_enemy behave global var

def game():
    if level < 10:
        new_enemy = enemy[0]

    print(new_enemy)

# print(new_enemy)   # It shows error becoz now it is in function and they have local space of new_enemy
game()