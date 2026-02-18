from logo import *
import os

print(logo)
print("********************************** Welcome to Secret Auction ************************")

def maxbid(bids):
    highest = 0
    winner=""
    for i in bids:
        bid_st = bids[i]
        if bid_st>highest:
            highest=bid_st
            winner=i

    print(f"The winner is {winner} with a highest bid of ${highest}")

bids={}

bidding=True

while bidding:
    name=input("Enter your name\n")
    price=int(input("Enter your bid\n$"))

    bids[name]=price

    choice=input("Are there any other bidders? Type 'Yes' or 'no':\n").lower()
    print("\n"*50)
    if choice=="no":
        bidding=False
        maxbid(bids)
