# Clean the list

# Write a program that creates a list of 10 random numbers in the range from 1 to 20.
# Then the program should remove all even numbers from the list using a loop.
# The program should print the original and updated lists.

# Write your code here
import random
import copy

my_list = [random.randint(1, 20) for i in range(10)]
copied_list = copy.copy(my_list)

for i in range(len(my_list) - 1, -1, -1):
    if my_list[i] % 2 == 0:
        del my_list[i]

print(copied_list)
print(my_list)