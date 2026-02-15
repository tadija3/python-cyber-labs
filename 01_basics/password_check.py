password = input("Enter your password: ")
if len(password) < 8:
    print("Password must be at least 8 characters long.")
elif password.isdigit():
    print("Password cannot be entierly numeric.")
else:
    print("Password is valid.")