# Square list

# Write a program that creates a list of squares for numbers from -100 to 100. Use the list() function to create the list.
# Finally, print the resulting list on the screen.

# Write your code here

my_list = list()

for i in range(-100, 101):
    my_list.append(i ** 2)

print(my_list)