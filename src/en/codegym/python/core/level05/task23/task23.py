# Reverse Tuple

# Write a program that creates a tuple from an arbitrary number of elements input by the user.
# Then the program should output the tuple in reverse order using slicing.

# Write your code here
my_list = []

number = int(input("Give me number of elements you want to add: "))

print(f"Provide {number} elements: ")
for i in range(number):
    my_list.append(input())

my_tuple = tuple(my_list)
print(tuple(my_tuple[::-1]))