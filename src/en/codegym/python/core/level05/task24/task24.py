# Negative Tuples

# Write a program that creates a tuple of 7 elements, requested from the user.
# Then, the program should display the third from the end and the penultimate element of the tuple using negative indices.

# Write your code here
user_list = []
print("Provide tuple elements")
for i in range(7):
    user_list.append(input("Give me the next element: "))

user_tuple = tuple(user_list)

print(user_tuple[-3])
print(user_tuple[-2])