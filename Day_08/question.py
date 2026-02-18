# def calculate_love_score(name1, name2):
#
#     combined=name1+name2.lower()
#
#     true=0
#     love=0
#
#     for letter in "true":
#         true+=combined.count(letter)
#
#     for letter in "love":
#         love+=combined.count(letter)
#
#     print(f"Love score {str(true)+str(love)}")
#
# calculate_love_score("Angela Yu","Jack Bauer")

def calculate_love_score(name1, name2):

    count1=0
    count2=0

    for i in "true":
        count1+=name1.lower().count(i)
        count1+=name2.lower().count(i)

    for i in "love":
        count2+=name1.lower().count(i)
        count2+=name2.lower().count(i)

    print(f"Love score {str(count1) + str(count2)}")

calculate_love_score("Angela Yu", "Jack Bauer")
