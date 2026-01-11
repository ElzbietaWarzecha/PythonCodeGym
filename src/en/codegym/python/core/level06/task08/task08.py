# Multiplicity

# Create an empty set.
# Request 5 numbers from the user sequentially.
# For each, create a separate set and add it to the initial one.
# Display the resulting set on the screen.

# Write your code here

user_set = set()

for i in range(5):
    number = int(input("Provide number: "))
    set_1 = set([number])
    user_set = user_set | set_1

print(user_set)