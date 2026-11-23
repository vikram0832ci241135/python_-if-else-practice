
username = "vikram"
password = "python123"
is_verified = True
is_blocked = False

entered_username = input("Enter username: ")
entered_password = input("Enter password: ")

login_successful = (
    entered_username == username
    and entered_password == password
    and is_verified
    and not is_blocked
)

print("Login Successful:", login_successful)

if login_successful:
    print("Welcome to your account!")
else:
    print("Invalid credentials or account unavailable.")
