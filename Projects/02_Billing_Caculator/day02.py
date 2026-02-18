# Billing calculator

print("Welcome to the tip calculator")

total=int(input("What was the total bill ? (in Rs) : "))
tip=int(input("How much tip would you like to give ? 10 , 12, or 15"))

tip/=100

ppl = int(input("How many people to split the bill ? "))

pay = round((total+(total*tip))/ppl,2)

print(f"Each person should pay (in Rs) : {pay}")


