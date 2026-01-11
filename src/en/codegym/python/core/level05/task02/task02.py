# Waiting for stop

# Write a program that creates an empty list using square brackets [] and adds elements to it, requested from the user.
# The input of elements should continue until the user enters the word "stop". Then the program should print the final list.

# Write your code here

my_list = []

word = ""

while word != "stop":
    word = input("Give me a word: ")
    if word != "stop":
        my_list.append(word)

print(my_list)