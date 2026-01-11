# Random Function

# Write a function generate_random_number() that prints a random number from -200 to 0.

# Write your code here
import random

def generate_random_number():
    num = random.randint(-200, 0)
    print("Generated number: " + str(num))
    
generate_random_number()
