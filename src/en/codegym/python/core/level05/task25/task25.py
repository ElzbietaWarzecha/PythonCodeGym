# Adding an Element

# Write a program that creates a tuple with 5 elements entered by the user.
# Then the program should prompt the user for a new element and add it to the end of the tuple, creating a new tuple.
# The program should output the updated tuple.

# Write your code here
user_list = []
print("Provide tuple elements")
for i in range(5):
    user_list.append(input("Give me the next element: "))

user_tuple = tuple(user_list)

element = input("Provide additional element: ")

new_list = list(user_tuple)
new_list.append(element)
new_tuple = tuple(new_list)
print(new_tuple)
