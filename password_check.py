while True:
    password = input("Enter a test password: ")

    if len(password) < 15:
        print("Too short. Use at least 15 characters.")
    elif len(password) >= 20:
        print("Excellent length.")
        break
    else:
        print("Good length.")
        break
