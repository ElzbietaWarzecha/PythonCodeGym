# Leap Year

# Write a program that asks the user for a year and checks if it is a leap year.
# Use logical operators to check the conditions for a leap year.
# A leap year is divisible by 4, but not divisible by 100, except for years that are divisible by 400.

# Write your code here
year = int(input("Provide year number: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not leap year")