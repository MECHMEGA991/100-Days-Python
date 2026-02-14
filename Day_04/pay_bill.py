import random

friends=["Alice","Bob","Charlie","David","Rahul"]

# 1 Option
rand=random.randint(1,len(friends))

print("Who's gonna pay the bill? (random)")
# print(friends[rand])

# 2 Option

print(random.choice(friends))

# print(len(friends)-1) #4 It is last element that can access
print(len(friends)) # 5

# Nested list

li=["Apple","Mango","Orange"]
li2=["Rose","Gulab","Lily","Lotus"]

# li3=li+li2

print(li[0][-2])  # apple l

li3=[li,li2]

print(li3[1][-4])
print(li3)


