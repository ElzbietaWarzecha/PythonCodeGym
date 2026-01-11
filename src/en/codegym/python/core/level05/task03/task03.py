# Random Program

# Write a program that creates a list of random elements, prints the length of the list, and then the first and last elements of the list.

# Write your code here
import random

my_list = []

for i in range(5):
    my_list.append(random.randrange(1, 101))

print("List length: " + str(len(my_list)))
print("First element: " + str(my_list[0]))
print("Last element: " + str(my_list[len(my_list)-1]))