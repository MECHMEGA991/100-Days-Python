from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu= Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

leave=False

# print(menu.get_items())
while not leave:

    choice=input("What would you like? ("+menu.get_items()+"): ").lower()

    if choice == "exit":
        leave=True

    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink=menu.find_drink(choice)

        if drink and coffee_maker.is_resource_sufficient(drink):

            if  money_machine.make_payment(drink.cost):

                coffee_maker.make_coffee(drink)







