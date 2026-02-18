import random

word_list=["camel","apple","chocolate"]

word=random.choice(word_list)
print(word)

# Place Holder

placeholder=""

for i in range(len(word)):
    placeholder+="_"

print(placeholder)

# print(guess)

game_over=False
guessed=[]

count=5

while not game_over:
    guess=input("Guess a letter ").lower()
    display = ""

    for ch in word.lower():
        if ch==guess:
            display+=ch
            guessed.append(guess)

        elif ch in guessed:
            display+=ch

        else:
            display+="_"


    print(display)

    if "_" not in display:
        print("You won")
        game_over=True

    if count==0:
        print("You lose")



# Blank space