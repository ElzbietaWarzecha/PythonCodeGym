# Cleaning

# Write a program that takes a string from the user and performs the following operations:
# Removes spaces at the beginning and end of the string using the strip() method.
# Converts all characters of the string to lowercase using the lower() method.
# Converts all characters of the string to uppercase using the upper() method.
# Prints the results of each operation.

# Write your code here
user_string = input("Provide a string: ")

strip_str = user_string.strip()
lower_str = user_string.lower()
upper_str = user_string.upper()

print(f"""Strip result: {strip_str}
lower result: {lower_str}
upper result: {upper_str}""")