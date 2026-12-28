import string

common_passwords = ["password1!", "p@ssw0rd", "passw0rd!", "qwerty123!", "admin@123"]

while True:
    password = input("Enter a test password: ")
    problems = []

    if password.lower() in common_passwords:
        problems.append("It is too common.")
    if len(password) < 8:
        problems.append("Use at least 8 characters.")
    if not any(c.isupper() for c in password):
        problems.append("Add an uppercase letter.")
    if not any(c.isdigit() for c in password):
        problems.append("Add a number.")
    if not any(c in string.punctuation for c in password):
        problems.append("Add a special character, such as @ or *.")

    if problems:
        for problem in problems:
            print("-", problem)
    else:
        print("Password accepted.")
        break
