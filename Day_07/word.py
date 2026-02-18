import random

word_list=["camel","apple","chocolate"]

word=random.choice(word_list)
print(word)

guess=input("Guess a letter ").lower()
print(guess)

for ch in word:
    if ch==guess:
        print("Right")
    else:
        print("Wrong")


# while True:
#     guess=input("Guess a letter ").lower()
#     count=5
#     while count>0 :
#         if guess in word.lower():
#             print("correct")
#             break
#
#         else:
#             count-=1
#             print(f"Incorrect\nGuesses left {count}")
#             break
#
#     if count==0:
#         print("You loose")
#         break

