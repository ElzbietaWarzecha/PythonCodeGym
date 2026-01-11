# Substring extraction.

# Write a program that takes a string from the user and extracts substrings using slices.
# The program should:
# Extract the substring from the 3rd to the 8th character (index) inclusive.
# Extract the substring from the 5th character (index) to the end of the string.
# Print both substrings.

# Write your code here
user_string = input("Provide a string: ")
substring_3_8 = user_string[3:9]
substring_5_end = user_string[5:]
print(f"Both substrings are: {substring_3_8} and {substring_5_end}")