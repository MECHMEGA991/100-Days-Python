import random

stages = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========''']

word_list = ["camel", "apple", "chocolate"]

word = random.choice(word_list)
print(word)

# Place Holder

placeholder = ""

for i in range(len(word)):
    placeholder += "_"

print(placeholder)

# print(guess)

game_over = False
guessed = []

lives = 0

while not game_over:
    guess = input("Guess a letter ").lower()
    display = ""

    for ch in word.lower():
        if ch == guess:
            display += ch
            guessed.append(guess)

        elif ch in guessed:
            display += ch

        else:
            display += "_"

    if guess not in word:
        lives += 1

    print(display)

    if "_" not in display:
        print("You won")
        game_over = True

    if lives==6:
        print("You loose")
        game_over=True

    print(stages[lives])
