from art import *
from data import *
import random


#Formate Data
def formate(randA):

    a_name=randA["name"]
    a_desc=randA["description"]
    a_region=randA["country"]

    return f"{a_name}, {a_desc}, from {a_region}"

def check(a_followers,b_followers,guess):

    if a_followers > b_followers :
        return guess=="a"
    else:
        return guess=="b"

print(logo)
print("\nWelcome to Higher Lower Game!")
score=0
randB=random.choice(data)

game_over=False

while not game_over:

    randA=randB
    randB=random.choice(data)

    if randA == randB:
        randB=random.choice(data)

    print(f"Compare A: {formate(randA)}")

    print(vs)

    print(f"Compare B: {formate(randB)}")

    a_followers=randA["follower_count"]
    b_followers=randB["follower_count"]

    guess=input("Who has more followers? A or B : ").lower()
    # print(guess)

    is_correct = check(a_followers,b_followers,guess)

    if is_correct:
        print("You are correct!")
        score+=1
    else:
        print("Sorry that wrong ")
        print("Final score",score)
        game_over=True
