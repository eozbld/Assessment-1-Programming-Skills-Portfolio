# Define the correct password
correct_password = "12345"

# Maximum allowed attempts and counter for used tries
max_attempts = 5
attempts_used = 0

# Repeat until the right password is entered or attempts run out
while attempts_used < max_attempts:
    password = input("Enter the password: ")

    # Reject empty or whitespace-only input without counting it as a wrong guess
    if password == "" or password.strip() == "":
        print("Password cannot be empty. Please try again.")
        continue 

    attempts_used = attempts_used + 1  # Record this attempt

    # character comparison 
    if password == correct_password:
        print("Access granted. Correct password.")
        break  # Exit the loop on success
    else:
        remaining = max_attempts - attempts_used  # Leftover attempts

        # Inform the user of remaining tries or alert message
        if remaining > 0:
            print("Wrong password. Attempts remaining:", remaining)
        else:
            print("Maximum attempts reached.")