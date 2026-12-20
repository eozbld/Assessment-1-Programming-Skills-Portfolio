# Dictionary mapping month numbers (1-12) to days
days_in_month = {
    1: 31, 2: 28, 3: 31, 4: 30,
    5: 31, 6: 30, 7: 31, 8: 31,
    9: 30, 10: 31, 11: 30, 12: 31}

# Ask user for month number
month_text = input("Enter month number (1-12):").strip()

# Check that input contains only digits before converting
if month_text.isdigit():
    month = int(month_text)

    if month in days_in_month:
        days = days_in_month[month]

        # Ask about leap year only for February
        if month == 2:
            leap = input("Is it a leap year? (yes/no):").strip().lower()
            if leap == "yes":
                days = 29

        print("Number of days:", days)
    else:
        print("Invalid month number.")
else:
    print("Invalid input.")