# Indexing
import random

# Write a program that creates a set of random numbers ranging from 1 to 50.
# Then the program should output all elements of the set along with their "indexes" using the enumerate() function.

# Write your code here
random_set = {random.randrange(1, 51) for i in range(10)}

for index, element in enumerate(random_set):
    print(f"Index: {index}, Element: {element}")
