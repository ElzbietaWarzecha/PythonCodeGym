# Maximalist

# Write a function find_max(a, b) that takes two numbers as arguments and returns the greater of them.
# If the numbers are equal, the function should return either.
# Then write a program that prompts the user for two numbers, calls this function, and prints the result.

# Write your code here

def find_max(a, b):
    if a > b:
        return a
    else:
        return b
        
a = int(input("Give me first number: "))
b = int(input("Give me second number: "))

max = find_max(a, b)
print("Greater is: " + str(max))