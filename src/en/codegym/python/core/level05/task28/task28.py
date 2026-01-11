# The Most Important Tuple

# Write a program that creates a tuple containing several nested tuples of integers.
# The program should use a for loop to find the maximum element in the nested tuples and print the result.

# Write your code here
tuple_1 = (9, 0)
tuple_2 = (5, 6)
tuple_3 = (60, -5)

tuple_mix = (tuple_1, tuple_2, tuple_3)

max = 0

for i in tuple_mix:
    for number in i:
        if number > max:
            max = number

print(str(max))
