from hangman_obj import *
import random

print("******************* Welcome to Hangman Game ************************")
print(logo)

# Choosing random word from library and initialize lives
lives=6
choose_word=random.choice(words_list)
print(choose_word)

print("********************** You have only 6 lives to choose a correct Word *************************")


# Creating placeholder

placeholder = ""

for i in range(len(choose_word)):
    placeholder+="_"

print("Word to guess "+placeholder)

# Looping whole content using while loop to exit the game

game_over=False
correct=[]

while not game_over:
    guess=input("Guess a word : ").lower()

    if guess in correct:
        print(f"You already guessed try different word than {guess}")

    display=""

    for ch in choose_word.lower():
        if ch == guess:
            display+=ch
            correct.append(guess)

        elif ch in correct:
            display+=ch
        else:
            display+="_"

    if guess not in choose_word:
        lives-=1
        print(f"****************************** You have {lives} remaining lives **************************")




    print(display)

# Correct Guess of word

    if "_" not in display:
        game_over=True
        print("You won")

# Wrong Guess of word

    if lives==0:
        game_over=True
        print("You Loose")

# Displaying hangman

    print(stages[lives])



