# for loop

# fruits=["Apple","Mango","Pear"]
#
# for i in fruits:
#     print(i)
#     print(i+" "+"pie")
#     print(fruits)
# print(fruits)

students=[10,12,85,45,20,17,69,34,87,95,42,75,33,22,66,94]

print(f"Max marks: {max(students)}")
print(f"Total marks: {sum(students)}")

sum=0

for i in students:
    sum+=i

max=0
for m in students:
    if m>max:
        max=m


print(f"Sum = {sum}")
print(f"Max = {max}")
