# Sorting strings by length

# Write a program that creates a list of 5 strings, entered by the user.
# Then the program should sort the list by the lengths of the strings and output the sorted list.

# Write your code here
user_list = []

for i in range(5):
    user_list.append(input("Provide any text: "))

def get_length(word):
    return len(word)

desc_list = sorted(user_list, key=get_length)

print(desc_list)