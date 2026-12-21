def check_even_or_odd(number):

    if number % 2 == 0:
        return str(number) + " is even."
    else:
        return str(number) + " is odd."


def main():

    text = input("Enter a number: ").strip()

    if text.isdigit():
        number = int(text)
        message = check_even_or_odd(number)
        print(message)
    else:
        print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()