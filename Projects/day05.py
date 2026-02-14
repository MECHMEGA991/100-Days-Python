import random
print("Welcome to PyPassword Generator!!")

letters=int(input("Enter how many letters would you like in your password?\n"))
symbols=int(input("Enter how many symbols would you like?\n"))
numbers=int(input("Enter how many numbers would you like?\n"))

letter=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
num = ['0','1','2','3','4','5','6','7','8','9']
sym=['!','@','#','$','%','^','&','*']

# password=""
password_li=[]
for i in range(1,letters + 1):

    rand=random.choice(letter)
    password_li+=rand
for i in range(1,symbols + 1):

    rand=random.choice(sym)
    password_li+=rand
for i in range(1,numbers + 1):

    rand=random.choice(num)
    password_li+=rand

# res=list(password)

# password=""
# for i in res:
#
#     rand=random.choice(res)
#     password+=rand

random.shuffle(password_li)
print(password_li)

password=""
for i in password_li:
    password+=i

print(f"Your password is : {password}")






