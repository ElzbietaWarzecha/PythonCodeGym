# Random Average

# Write a program that generates 10 random numbers in the range from 1 to 100 using the random library.
# Then calculate their average value and print it on the screen.

# Write your code here
import random

sum = 0

for i in range(10):
    wynik = random.randint(1, 100)
    sum += wynik

average = sum / 10

print("Average: " + str(average))