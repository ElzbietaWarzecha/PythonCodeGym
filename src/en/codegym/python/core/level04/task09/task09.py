# Access Denied

# Write a program that asks the user for a username and password.
# If the username is "admin" and the password is "1234", the program should print "Access Granted".
# Otherwise, the program should print "Access Denied".

# Write your code here
username = input("Provide username: ")
password = input("Provide password: ")

if username == "admin" and password == "1234":
    print("Access Granted")
else:
    print("Access Denied")