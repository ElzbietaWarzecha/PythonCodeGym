# The Fifth Element.

# Write a program that creates a list of 5 elements requested from the user.
# The program should display the list, then ask the user for an index of an element and display the value of the element at that index.

# Write your code here
my_list = list()

for i in range(5):
    element = input("Give me a value: ")
    my_list.append(element)

print(my_list)

index = int(input("Give me list index: "))
print("List element: " + my_list[index])