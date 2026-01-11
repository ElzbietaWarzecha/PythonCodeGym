# Summing all numbers

# Write a function sum_numbers(*args: int) -> int that takes any number of integers as arguments and returns their sum.
# Then write a program that calls this function with different sets of arguments and prints the result.

# Write your code here

def sum_numbers(*args: int)->int:
    sum=0
    for item in args:
        sum+=item
    return sum

print("The sum is: " + str(sum_numbers(0, 9, 12)))
print("The sum is: " + str(sum_numbers(-1, 8, -5)))
