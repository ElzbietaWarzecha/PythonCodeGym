# Cold Keys

# Write a program that creates several frozenset objects and uses them as keys in a dictionary.
# The program should:
# Create two frozenset from lists.
# Create a dictionary where the keys are frozenset and the values are strings.
# Print the dictionary.

# Write your code here
list_x = ["banana", "apple", "banana", "orange"]
list_y = ["banana", "apple"]

frozenset_list_x = frozenset(list_x)
frozenset_list_y = frozenset(list_y)

dic = {frozenset_list_x: "first", frozenset_list_y: "second"}
print(dic)