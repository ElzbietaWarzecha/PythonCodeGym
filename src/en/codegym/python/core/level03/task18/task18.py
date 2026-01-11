# Counting Money

# Write a program that prompts the user for numbers and sums them until the user enters a negative number.
# Use a while loop and the break statement to stop input when a negative number is entered.

# Write your code here
counter = 0
while True:
    number = int(input("Give me a number!"))
    if number < 0:
        break
    counter += number
print(str(counter))