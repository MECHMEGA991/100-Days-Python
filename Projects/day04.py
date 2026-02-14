import random
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

li=[rock,paper,scissors]

print("Welcome to Rock Paper Scissors game")
player=int(input("What you choose for rock 0, paper 1 or scissors 2 \n"))


computer=random.randint(0,2)
print(f"Your choice is {li[player]}")
print(f"Computer choice is {li[computer]}")

if (player>=3) or (player<0):
    print("Invalid choice or index out of range\nYou loose")

elif (player==0) and (computer==2):
    print("You won")
elif (player==0) and (computer==1):
    print("You loose")

elif player>computer:
    print("You loose")

elif computer>player:
    print("You loose")

elif player == computer:
    print("Draw")





