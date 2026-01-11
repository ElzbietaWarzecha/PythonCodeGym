# Clear but random

# Write a program that creates a set of 10 random numbers in the range from 1 to 100.
# The program should get the subset of all even numbers from this set and print it.

# Write your code here
import random

user_set = set()
subsett = set()

for i in range(10):
    user_set.add(random.randrange(1, 101))

for number in user_set:
    if number % 2 == 0:
        subsett.add(number)

print(subsett)