# Ternary Operator

# Write a program that asks the user for a number and uses the ternary operator to check whether it is even or odd.
# Display the appropriate message.

# Write your code here
number = int(input("Give me a number: "))
isEven = 1 if number % 2 == 0 else 0
print(str(number) + " is even number") if isEven == 1 else print(str(number) + " is odd number")