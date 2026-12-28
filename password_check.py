password = input("Enter a test password: ")

if len(password) < 15:
    print("Too short. Use at least 15 characters.")
else:
    print("Good length.")
