# String Search

# Write a program that creates a list of 10 elements.
# The program asks the user to enter a string and then checks if it is in the list.

# Write your code here
my_list = list()

for i in range(10):
    my_list.append("word " + str(i))

word = input("Give a word: ")
if word in my_list:
    print("Word is in the list")
else:
    print("Word is not on the list")