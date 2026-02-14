
# Conditional statement

print("Welcome to the rollarcoaster")

height=int(input("Enter you height in cm "))

# If else, if elif else Nested if else
bill =0
if height>=120:
    print("You can ride ")
    age = int(input("Enter your age "))
    if age>18:
        bill = 12
        print("You have to pay $12")
    elif (age>=12) and (age<=18):
        bill = 7
        print("You have to pay $7")
    else:
        bill = 5
        print("You have to pay only $5")

    pic = input("Do you want a Photo ? type y for yes or n for no ")
    if pic == "y":
        bill+=3

    print(f"Your Total bill is {bill}")


else:
    print("Sorry you have to grow taller before you can ride")

# Ternary Operator

# n=int(input("Enter the value of n: "))
#
# result = "Even" if n%2==0 else "Odd"
#
# print(result)

# Nested if else



