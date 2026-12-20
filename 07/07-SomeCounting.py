# 1. Count up from 0 to 50 in increments of 1
print("---0 to 50 (step 1)---")
for number in range(0, 51, 1):  # Stop value is 51 so 50 is included
    print(number)

# 2. Count down from 50 to 0 in decrements of 1
print("\n---50 to 0 (step -1)---")
for number in range(50, -1, -1):  # Stop value is -1 so 0 is included
    print(number)

# 3. Count up from 30 to 50 in increments of 1
print("\n---30 to 50 (step 1)---")
for number in range(30, 51, 1):  # Stop value is 51 so 50 is included
    print(number)

# 4. Count down from 50 to 10 in decrements of 2
print("\n---50 to 10 (step -2)---")
for number in range(50, 9, -2):  # Stop value is 9 so 10 is included
    print(number)

# 5. Count up from 100 to 200 in increments of 5
print("\n---100 to 200 (step 5)---")
for number in range(100, 201, 5):  # Stop value is 201 so 200 is included
    print(number)