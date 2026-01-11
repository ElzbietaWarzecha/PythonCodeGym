# Fruit Bowl  

# Write a program that creates a set containing the names of a few fruits.  
# Then the program should ask the user for the name of a fruit to remove and delete it from the set using the discard() method.  
# The program should output the updated set.  
# If the element is not found, the program should continue execution without an error.  

# Write your code here
fruits = {"apple", "manzana", "jabłko"}

user_fruit = input("Provide fruit name: ")

fruits.discard(user_fruit)

print(fruits)