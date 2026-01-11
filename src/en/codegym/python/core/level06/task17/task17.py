# Substring search.

# Write a program that takes a string and a substring from the user.
# The program should check if the substring is in the string using the in operator,
# find the first occurrence of the substring using the find() method, and
# count the number of occurrences of the substring using the count() method.
# The program should output all the results.

# Write your code here
user_string = input("Provide a string: ")
user_substring = input("Provide a substring: ")

is_a_substring = user_substring in user_string

first_occurrence = user_string.find(user_substring)

number_of_occurrences = user_string.count(user_substring)

print(f"""Is a substring: {is_a_substring}
        first occurrence: {first_occurrence}
        number of occurrences: {number_of_occurrences}""")