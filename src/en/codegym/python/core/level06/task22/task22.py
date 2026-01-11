# Reordering.

# Write a program that takes a string of several words separated by commas from the user.
# The program should:
# Split the string into a list of words using the split() method.
# Join this list of words into a single string using the join() method, separating the words with spaces.
# Print the results of each operation.

# Write your code here
string_commas = input("Provide some strings separated with commas: ")
words = string_commas.split(',')
print(f"To list: {words}")
back_again = ' '.join(words)
print(f"Separated again: {back_again}")
