# Tuple Grouping

# Write a program that creates a tuple of 6 elements requested from the user.
# Then the program should group them into 3 tuples of 2 elements each.
# Then combine the 1st and 3rd tuples and print the updated tuple on the screen.

# Write your code here
input_list = []

for i in range(6):
    input_list.append(input("Provide value: "))

tuple_1 = tuple(input_list[:2:])
tuple_2 = tuple(input_list[2:4])
tuple_3 = tuple(input_list[4::])

combined_list = list(tuple_1) + list(tuple_3)

combined_tuple = tuple(combined_list)
print(combined_tuple)