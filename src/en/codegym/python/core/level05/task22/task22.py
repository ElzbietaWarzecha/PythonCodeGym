# Tuple Index

# Write a program that creates a tuple of 5 elements entered by the user.
# Then the program should ask the user for the index of an element and output the value of the element at that index.
# If the index is out of bounds, the program should output an appropriate message.

# Write your code here
my_list = []

print("Provide 5 elements: ")
for i in range(5):
    my_list.append(input())

my_tuple = tuple(my_list)

index = int(input("Provide element index that you want to retrieve: "))

if index >= len(my_tuple):
    print("Out of bound error")
else:
    print(f"Element at provided index is: {my_tuple[index]}")