# Unpacking

# Write a program that creates a tuple of 3 elements (e.g., name, age, city).
# Then the program should unpack the tuple into separate variables and print each variable.

# Write your code here
my_tuple = ("Ela", 31, "Kraków")
name, age, city = my_tuple
print(f"Name: " + name)
print(f"Age: " + str(age))
print(f"City: " + city)