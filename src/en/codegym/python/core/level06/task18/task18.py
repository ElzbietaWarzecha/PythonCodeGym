# Characters in a string

# Write a program that takes a string input from the user, prints its length,
# and then prompts the user for an index.
# The program should print the character of the string at that index.
# If the index is out of bounds, the program should print an appropriate message.

# Write your code here
string_1 = input("Provide a string: ")
print(f"String length: {len(string_1)}")
index = int(input("Provide string index: "))
if index < len(string_1):
    print(f"Char at index: {string_1[index]}")
else:
    print("Provided index is out of bound")