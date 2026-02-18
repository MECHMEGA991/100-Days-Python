from art import *

print(calculator)

print("Welcome to the calculator")

def add(a,b):
    """It returns the sum of two numbers""" # docstrings
    return a+b
def sub(a,b):
    """It returns the difference btw two numbers"""
    return a-b
def mul(a,b):
    """It returns the product of two numbers"""
    return a*b

def div(a,b):
    """It returns the quotient of two numbers"""
    # if b==0:
        # print("Invalid division")
        # return None # It shows error if we divide and add value in res so we use continue so it never assign res value

    return a/b

a=int(input("Enter the first number: "))
print("+\n-\n*\n/")


# check=True
while True:

    op=input("Enter the operation to perform : ")
    b=int(input("Enter the second number: "))

    match op:

        case "+":
            res=add(a,b)

        case "-":
            res=sub(a,b)

        case "*":
            res=mul(a,b)

        case "/":
            if b==0:
                print("Cannot divide by zero")
                continue
            res=div(a,b)

        case _:
            print("Invalid operation")
            continue

    print(f"Result : {a} {op} {b} = {res}")

    ch=input("Would you like to perform another operation in the result type (y/n)\n").lower()

    if ch=="y":
        a=res
    else:
        print("Exiting the program")
        break

