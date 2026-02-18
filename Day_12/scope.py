# Every variable have their scope
# a=5 # Global variable
#
# print(a) # 9
# a=9
# def var():
#     a=6 # Local variable of var func only valid in var func
#     print(a)
#
# var()
# print(a)

b=6 # Global scope can access inside the function / Global namespace
def var():
    a=10  # Local namespace can access outside the function
    print(b)
    print(a)
var()
# print(a) # Shows error

# Namespace
# Every name (variable, function, class, etc.) exists in a namespace, which maps the name to an object in memory.

# Global constant
# In python for Global constant we use capital word

PI=3.14 # This is global value

def area(r):
    print(PI*r*r)

area(1)