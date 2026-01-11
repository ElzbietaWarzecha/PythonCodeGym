# Negative slicing

# Write a program that takes a string from the user and
# performs the following operations using negative indices and slices:
# Extracts the last three characters of the string.
# Extracts the string excluding the last character.
# Reverses the string.
# Displays all three results.

# Write your code here
user_string = input("Provide a string: ")
last_3 = user_string[-3:]
sliced_string = user_string[:-1]
reversed_string = user_string[-1::-1]
print(f'''All the results are here:
{last_3}
{sliced_string}
{reversed_string}''')