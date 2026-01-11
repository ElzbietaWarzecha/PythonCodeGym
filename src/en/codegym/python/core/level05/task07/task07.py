# Who wants more?

# Write a program that creates an empty list, then prompts the user for 5 elements and adds them to the list using the append() method.
# After that, the program should output the final list.

# Write your code here
my_list = list()

for i in range(5):
    word = input("Give me a word: ")
    my_list.append(word)

print(my_list)