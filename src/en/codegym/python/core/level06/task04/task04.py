# Detective

# Write a function set_detector that iterates over the list (tuple) of its arguments and determines whether there is a set among them.
# Call the function set_detector with different sets of parameters (with and without a set).

# Write your code here
def set_detector(*user_tuples):
    for tup in user_tuples:
        if type(tup) is set:
            return True
    return False

tuple1 = {(1,2,3),}
tuple2 = (1, 2)

print(set_detector(tuple2, tuple1))
print(set_detector(tuple2))