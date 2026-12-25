#login sysytem
system = "python123"
attempts = 3
while attempts > 0:
    password = input("Enter the password: ")
    if password == system:
        print("Access granted!")
        break
    else:
        attempts -= 1
        print(f"Incorrect password. You have {attempts} attempts left.")