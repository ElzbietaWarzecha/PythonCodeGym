# Filtering

# Write a program that creates a list of 20 random numbers in the range from 1 to 100 using List Comprehension.
# Then, using List Comprehension, create a new list containing only the even numbers from the original list.
# The program should output both lists.

# Write your code here
import random

random_list = [random.randint(1, 100) for i in range(20)]

new_list = [random_list[i] for i in range(20) if random_list[i] % 2 ==0]

print(random_list)
print(new_list)