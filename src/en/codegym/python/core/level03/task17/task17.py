# Odd

# Write a program that prints numbers from 1 to 100, skipping even numbers.
# Use a while loop and the continue statement to skip even numbers.

# Write your code here
count = 0
while count < 100:
    count += 1
    if count % 2 == 0:
        continue
    print(count)

