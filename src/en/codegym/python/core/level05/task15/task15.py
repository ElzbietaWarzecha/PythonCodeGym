# Sorting

# Write a program that creates a list of 10 random numbers in the range from 1 to 100.
# Then sort it in ascending and descending order.
# The program should print the original list, the sorted list in ascending order, and the sorted list in descending order.

# Write your code here
import random

random_list = [random.randint(1, 100) for i in range(10)]

asc_list = sorted(random_list)
desc_list = sorted(random_list, reverse=True)

print(random_list)
print(asc_list)
print(desc_list)