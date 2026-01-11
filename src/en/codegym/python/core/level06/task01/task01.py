# Creating sets

# Write a program that creates 5 sets:
# a set with 0 elements,
# a set with 1 element,
# a set with 5 elements,
# a set with 100 elements,
# a set with 1000 elements

# Write your code here
set0 = set()
set1 = {1}
set2 = {1,2,3,4,5}

list100 = []
for i in range(100):
    list100.append(i)

set3 = set(list100)

list1000 = []
for i in range(1000):
    list1000.append(i)

set4 = set(list1000)

print(set3)
print(set4)