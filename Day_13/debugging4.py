
# age=int(input("How old ar you?")) # twelve
#
# if age>18:
#     print("You can drive at age {18}")

try:
    age=int(input("How old ar you?"))
except ValueError:
    print("Please enter a valid value such numerical value 15")
    age = int(input("How old ar you?"))

if age>18:
    print(f"You can drive at age {age}")

