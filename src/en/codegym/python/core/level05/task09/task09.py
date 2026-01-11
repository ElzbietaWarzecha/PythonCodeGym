# First Out

# Write a program that creates a list of 5 elements, asks the user for an element to delete,
# and removes the first found element from the list using the remove() method.
# The program should output the updated list.

# Write your code here
my_list = ["jeden", "dwa", "trzy", "cztery", "piec"]

to_delete = input("Give me a word to delete: ")

my_list.remove(to_delete)

print(my_list)