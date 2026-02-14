
print("Welcome to Python Pizza Deliveries! ")

size=input("What size pizza do you want? S, M or L : ")
pep = input("Do you want extra pepperoni Y or N: ")
chz = input("Do you want extra cheese? Y or N : ")

bill =0
if size == "S":
    bill=15
    if pep == "Y":
        bill +=2
elif size == "M":
    bill=20
    if pep == "Y":
        bill +=3
elif size == "L":
    bill=25
    if pep == "Y":
        bill +=2
else:
    print("Enter coorect input")
if chz =="Y":
    bill+=1

print(f"Your Total bill is {bill}")
