# Unique List.

# Write a program that creates a list of 10 elements, requested from the user.
# Then the program should create a set from the list elements to keep only unique elements and print the resulting set.

# Write your code here
user_list = list()

for i in range(10):
    user_list.append(input("Provide element: "))

user_set = set(user_list)
print(user_set)
