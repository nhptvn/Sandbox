MIN_LENGTH = 8
password = input("Enter a password: ")
while len(password) < MIN_LENGTH:
    print("Too short")
    password = input("Enter a password: ")
print("*" * len(password))