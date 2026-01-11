# Sorting Without Sorting

# Write a program that creates a list of 10 random numbers ranging from 1 to 100.
# Then, the program should create a copy of this list and sort the copy in ascending order without modifying the original list.
# The program should output both the original and the sorted lists.

# Write your code here
import random

random_list = [random.randint(1, 100) for i in range(10)]

copy_list = sorted(list(random_list))

print(random_list)
print(copy_list)
