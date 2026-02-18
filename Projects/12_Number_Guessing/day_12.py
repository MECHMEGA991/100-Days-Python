from logo import *
import random

print(logo)
print("Welcome to the Number Guessing Game!")
print("Computer says: I am thinking a number btw 1 to 100 Guess the number!")

level=input("Choose level 'Easy' or 'Hard\n").lower()

RAND= random.randint(1,100)
guess=0
if level == "easy":
    guess=5

elif level =="hard":
    guess=10

else:
    print(f"You enter invalid level by default easy mode on")
    guess=5

print(f"You have {guess} attempts to guess the correct number")

while guess > 0:
    num = int(input("Guess a number:\n"))

    if num == RAND:
        print(f"🎉 You guessed the correct number {RAND}!")
        break
    elif num > RAND:
        print("Too high")
    elif num < RAND:
        print("Too low")

    guess -= 1  # decrease attempts

    if guess == 0:
        print(f"💀 You ran out of attempts. The number was {RAND}. You lose!")
    else:
        print(f"You have {guess} attempts left to guess the correct number")
