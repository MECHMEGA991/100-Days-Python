from art import *
from resource import *

print(logo)

print("Welcome to the Coffee Machine")

def is_sufficient(order_ingredients):

    for i in order_ingredients:
        if order_ingredients[i] >= resources[i]:
            print(f"Sorry there is not enough {i}")
            return False
    return True

def process():
    print("Insert the coins. ")

    total=int(input("How many 500 notes: ")) * 500
    total+=int(input("How many 200 notes: ")) * 200
    total+=int(input("How many 100 notes: ")) * 100
    total+=int(input("How many 50 notes: ")) * 50

    return total

def transaction(money_received,drink_cost):

    if money_received >= drink_cost:
        global profit
        print(f"Here is Rs{money - drink_cost} in change")
        profit+=drink_cost
        return True
    else:
        print(f"Sorry that's not enough money. Money refunded.")
        return False

def make_coffee(drink_name,order_ingredients):

    for i in order_ingredients:
        resources[i]-=order_ingredients[i]

    print(f"Here is your {drink_name}☕. Enjoy!")




machine_off=False
profit=0
while not machine_off:
    choice=input("What would you like? (espresso/latte/cappuccino):").lower()

    if choice == "off":
        machine_off=True

    elif choice== "report":
        for key,values in resources.items():
            print(f"{key} : {values}")

        print(f"Profit: {profit}")

    else :
        drink = menu[choice]
        print(drink)

        if is_sufficient(drink["ingredients"]):
            money=process()
            if transaction(money,drink["cost"]):
                make_coffee(choice,drink["ingredients"])

