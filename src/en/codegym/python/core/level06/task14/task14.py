# Set Difference
import random

# Write a program that creates two sets, each consisting of 10 random numbers.
# The first set contains random numbers in the range from 1 to 20, and the second set contains random numbers in the range from 10 to 30.
# The program should find the difference of the first set with the second using the difference() method.
# And the symmetric difference using the symmetric_difference() method.
# The program should print both results.

# Write your code here
random_set_1 = {random.randrange(1, 21) for i in range(10)}
random_set_2 = {random.randrange(10, 31) for i in range(10)}

diff_set = random_set_1.difference(random_set_2)
sym_diff_set = random_set_1.symmetric_difference(random_set_2)
print(random_set_1)
print(random_set_2)
print(f"Difference result is: {diff_set}")
print(f"Symetric difference result is: {sym_diff_set}")