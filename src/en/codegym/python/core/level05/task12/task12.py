# Clear List

# Write a program that creates a list of 10 integers.
# Using a for loop, replace all even elements of the list with the string "even".
# The program should output the updated list.

# Write your code here
my_list = list()

for i in range(10):
    my_list.append(i)

for i in range(len(my_list)):
    if i % 2 == 0:
        my_list[i] = "even"

print(my_list)