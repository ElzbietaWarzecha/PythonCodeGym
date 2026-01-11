# Uncertainty

# Write a program that asks the user for two numbers.
# If the user doesn't provide a value (empty string), use the default value None for that number.
# Calculate and print the sum of these numbers.

# Write your code here
number1 = input("Provide first number: ")
number2 = input("Provide second number: ")
if number1 == "":
    number1 = None
if number2 == "":
    number2 = None
if number1 is None or number2 is None:
    print("Sum of the numbers is unknown")
else:
    sum = int(number1) + int(number2)
    print("Sum is: " + str(sum))