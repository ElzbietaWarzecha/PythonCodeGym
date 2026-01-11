# Freezing

# Write a program that creates several frozenset objects from different iterable objects (list, string).
# The program should:
# Create a frozenset from a list.
# Create a frozenset from a string.
# Perform union, intersection, difference, and symmetric difference of two frozenset sets.
# Output the results of each operation.

# Write your code here
list_x = ["banana", "apple", "banana", "orange"]
string_x = "pear"

frozenset_list = frozenset(list_x)
frozenset_string = frozenset(string_x)
fr_union = frozenset_string.union(frozenset_list)
print(f"Union: {fr_union}")

fr_intersection = frozenset_list.intersection(frozenset_string)
print(f"Intersection: {fr_intersection}")

fr_difference = frozenset_list.difference(frozenset_string)
print(f"Difference: {fr_difference}")

fr_sym_difference = frozenset_list.symmetric_difference(frozenset_string)
print(f"Symmetric difference: {fr_sym_difference}")