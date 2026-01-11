# 8th Grade Math

# Write a program that asks the user for a number and uses the math library to calculate and display the square root and factorial of that number.

# Write your code here
import math

number = int(input("Give ma a number: "))
squareRoot = math.sqrt(number)
factorial = math.factorial(number)
print("Square root: " + str(squareRoot) + ", factorial: " + str(factorial))