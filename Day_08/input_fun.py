# def greet(name): # Parameter
#     print("Hellow",name)
#     print(f"Nice to meet you {name}")
#
# # Function allows that take inputs p
# greet("Ankush") # arguments that passes
# greet("Rohan")
# greet("Angela")
#
#
#
# # positional arguments it means its order doesnt matter whether a=1 b=2 or b=1 a=2
# def greet2(name,loc):
#
#     print(f"Hello {name}\nWelcome to {loc}\nHope you enjoy our best places in {loc}\nBye {name}")
#
# # greet2("Ankush","Dubai")
# # greet2("Angela","London")
#
# # To resolve this problem
# # keyword arguments
#
# greet2(name="Rohan",loc="Vegas")
# greet2(loc="Vegas",name="Rohan")
#
# # same result

def calculate_love_score(name1, name2):
    li1 = ['T', 'R', 'U', 'E']
    li2 = ['L', 'O', 'V', 'E']

    count = 0
    count2 = 0

    for ch in li1:
        count += name1.lower().count(ch.lower())
        count += name2.lower().count(ch.lower())

    for ch in li2:
        count2 += name1.lower().count(ch.lower())
        count2 += name2.lower().count(ch.lower())

    print(str(count)+str(count2))

calculate_love_score("Angela Yu", "Jack Bauer")
