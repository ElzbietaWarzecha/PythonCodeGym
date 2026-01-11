# Eraser

# Write a program that creates a list of 10 elements, then replaces the elements from the third to the fifth with a single value requested from the user.
# The program should output the updated list.

# Write your code here
my_list = list()

for i in range(10):
    my_list.append(str(i))

word = input("Give me a word: ")

my_list[2:5] = word

print(my_list)