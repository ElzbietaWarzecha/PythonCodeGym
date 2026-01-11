# Slices

# Write a program that creates a list of 10 elements,
# prints the elements from the third to the seventh inclusive using slices,
# and prints the last three elements of the list using negative indices.

# Write your code here
my_list = list()

for i in range(10):
    my_list.append(i * 10)

sliced_list = my_list[2:7]
print(sliced_list)

second_sliced_list = my_list[-3:]
print(second_sliced_list)