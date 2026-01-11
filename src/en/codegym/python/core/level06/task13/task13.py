# Union and Intersection

# Write a program that creates two sets from elements entered by the user.
# The program should unite these sets using the union() method and find their intersection using the intersection() method.
# The program should output both results

# Write your code here
set_1 = set()
set_2 = set()

for i in range(5):
    set_1.add(input("Provide element: "))

for i in range(4):
    set_2.add(input("Provide element: "))

union_set = set_1.union(set_2)
print(f"Union set: {union_set}")

inter_set = set_1.intersection(set_2)
print(f"Intersection set: {inter_set}")