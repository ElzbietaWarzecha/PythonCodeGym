# Found a Cat

# Write a function create_cat_profile(name, age, breed="Unknown") that takes a name, age, and an optional parameter "breed" (default is "Unknown").
# The function should print the cat's profile in the format "Name: [name], Age: [age], Breed: [breed]".
# Then write a program that calls this function with various parameters.

# Write your code here
def create_cat_profile(name, age, breed="Unknown"):
    print(f"Name: {name}, Age: {age}, Breed: {breed}")

create_cat_profile("Józek", 4)
create_cat_profile("Baltazar", 7, "ggg")