# Round Math Wizard

# Write a program that asks the user for a floating-point number and rounds it down (using math.floor()),
# up (using math.ceil()), and to the nearest whole number (using round()).
# Display the results of all three roundings.

# Write your code here
import math

number = float(input("Give ma a float number: "))
roundDown = math.floor(number)
roundUp = math.ceil(number)
roundG = round(number)
print("Down: " + str(roundDown) + ", up: " + str(roundUp) + ", round: " + str(roundG))