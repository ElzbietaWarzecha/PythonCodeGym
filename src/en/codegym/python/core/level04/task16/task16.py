# Calculating Factorial

# Write a function factorial(n) that takes an integer n and returns its factorial. If n is 0, the function should return 1.
# The factorial of a number n is denoted as n! and is the product of all numbers from 1 to n.

# Write your code here

def factorial(n):
    if n == 0:
        return 1
    else:
        max = 1
        for i in range(1, n + 1):
            max = max * i
        return max
        
