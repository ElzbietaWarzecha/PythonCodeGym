# Random Argument

# Write a function print_random(a, b, c) that prints a randomly selected argument passed to it.

# Write your code here
import random

def print_random(a, b, c):
    ran = random.choice([a, b, c])
    print("Selected value: " + str(ran))
    
print_random(1, 2, 5)