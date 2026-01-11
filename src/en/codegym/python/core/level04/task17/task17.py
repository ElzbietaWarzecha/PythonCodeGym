# VAT

# Write a function calculate_total_cost(price, tax=0.2), which takes the price of the item and an optional tax parameter (default is 20%).
# The function should calculate and output the total cost of the item including tax.
# Then write a program that calls this function with various parameters.

# Write your code here

def calculate_total_cost(price, tax=0.2):
    print("Value with tax is: " + str(price * (1+tax)))

tax = float(input("Give me tax value: "))
price = float(input("Give me price: "))

calculate_total_cost(price, tax)
calculate_total_cost(price)