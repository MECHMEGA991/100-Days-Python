#
# a=6
#
# def fun():
#     # a+=10 # Shows error we can't modify global variable inside the function instead use global keyword but it avoids
#     global a
#     print(f"Inside function {a}")
#     a+=10
#
# fun()
# print(f"Outside function {a}")

# Instead doing this we usually prefer to return the value
a=6

def fun(a):

    # print(f"Inside function {a}")
    return a+10

print("Inside function: ", fun(a))
print(f"Outside function {a}")