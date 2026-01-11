# Cat Frenzy

# Write a program that maintains a set of the 5 most popular cat names.
# The user must try to guess them. When they guess a cat's name, it is removed from the set.
# The goal of the game is to guess all the cat names in as few attempts as possible.

# Write your code here
cats_set = {"Mruczek", "Puszek", "Filemon", "Bonifacy", "Mamba"}

counter = 0

while len(cats_set) > 0:
    user_name = input("Provide cat's name: ")
    counter += 1
    if user_name in cats_set:
        cats_set.remove(user_name)

print(f"Number of gueses: {counter}")
print("You have guessed all the cat names. Congratulations!")