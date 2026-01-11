# Sum of Tuples

# Write a program that creates a tuple containing several nested tuples of integers.
# The program should use a for loop to calculate the sum of all elements in the nested tuples and output the result.

# Write your code here
tuple_1 = (9, 0)
tuple_2 = (5, 6)
tuple_3 = (60, 78)

tuple_mix = (tuple_1, tuple_2, tuple_3)

sum = 0

for i in tuple_mix:
    for number in i:
        sum += number

print(str(sum))