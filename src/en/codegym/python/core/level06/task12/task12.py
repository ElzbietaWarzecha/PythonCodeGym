# Replacement

# Write a program that creates a set containing names of several fruits.
# The program should output the fruits to the screen.
# Then the program should ask the user for the index (considering the order of output to the screen) and a new fruit name for replacement.
# Then find the fruit by its index, replace it with the new name, and output the updated set.

# Write your code here

fruits = {"apple", "pear", "raspberry", "strawberry", "blueberry"}

print(fruits)

number = int(input("Provide element number: "))
name = input("Provide new element name: ")

to_list = list(fruits)

for index, element in enumerate(to_list):
    if index == number:
        to_list[index] = name

print(to_list)