# Next: Assignment 5 – Login attempts

# Allow an employee a maximum of 3 login attempts.

# Requirements:
# 1. Correct username: admin
# 2. Correct password: python123
# 3. If credentials are correct, print Login successful and stop.
# 4. If credentials are incorrect, print Invalid credentials.
# 5. After 3 failed attempts, print Account locked.
# Hint: Use a while loop, if-else and break.

attempts = 3

while attempts > 0:
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == "admin" and password == "python123":
        print("Login successful")
        break
    else:
        print("Invalid credentials")
        attempts -= 1
if attempts == 0:
    print("Account Locked")      


    
 