# Comparing is very simple

# Write a program that asks the user for two floating-point numbers and compares them using an allowed error margin epsilon.
# Display the comparison result on the screen.

# Write your code here
import math

number1 = float(input("Give ma a first number: "))
number2 = float(input("Give ma a second number: "))
epsilon = float(input("Give me an epsilon: "))

if abs(number1 - number2) < epsilon:
    print("Numbers are equal")
else:
    print("Numbers differ")