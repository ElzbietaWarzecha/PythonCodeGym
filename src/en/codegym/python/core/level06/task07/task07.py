# Random Sets

# Write a program that generates:
# One list of random elements from 0 to 99.
# A second list of random elements from 50 to 125.
# Then convert the lists into sets.
# Add the first set to the second.
# Display the number of elements in the resulting set on the screen.

# Write your code here
import random

random_list_1 = [random.randrange(0, 100) for i in range(10)]
random_list_2 = [random.randrange(50, 126) for i in range(10)]

set_1 = set(random_list_1)
set_2 = set(random_list_2)

combined_set = set_1 | set_2

print(len(combined_set))