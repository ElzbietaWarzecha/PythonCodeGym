# Custom Tuple

# Write a program that creates a tuple from an arbitrary number of elements entered by the user.
# Then, the program should print the last element of the tuple.
# If the tuple is empty, the program should display a message about it.

# Write your code here
user_list = []
number = int(input("Provide number of tuple elements: "))
print("Provide elements: ")
for i in range(number):
    user_list.append(input())

user_tuple = tuple(user_list)

if len(user_tuple) != 0 :
    print(user_tuple[-1])
else:
    print("The tuple is empty!")

