# Get user input (name and hometown)
name = input("Enter your full name:").strip()
hometown = input("Enter your hometown:").strip()

# Keep asking for age until user enters a valid number
while True:
    age_input = input("Enter your age:").strip()
    try:
        age = int(age_input)
        break  # valid integer, exit the loop
    except ValueError:
        print("Invalid input. Please enter a number.")

# Store the values in a dictionary with appropriate data types
person = {
    "name": name,
    "hometown": hometown,
    "age": age}

# Print all values on separate lines using one print() statement
print(f"{person['name']}\n{person['hometown']}\n{person['age']}")