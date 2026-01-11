# Element Removal

# Write a program that creates a list of 5 elements, prompts the user for the index of an element to remove
# and removes the element at that index using the pop() method.
# The program should output the updated list and the removed element.
# If the index does not exist, the program should display a message about it.

# Write your code here
my_list = ["jeden", "dwa", "trzy", "cztery", "piec"]

index = int(input("Give me an index: "))

if index >= 0 and index < len(my_list):
    removed = my_list.pop(index)
    print(removed)
    print(my_list)
else:
    print("Index out of bound")