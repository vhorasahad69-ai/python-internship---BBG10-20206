class
InvalidNumberError(Exception):
    pass

while True:
    try:
        num = int(input("\n5. Enter a number between 1 and 10: "))

    if num < 1 or num > 10:
        raise
InvalidNumberError("Number must be between 1 and 10.")

    print("Valid number:",num)

    break

    except ValueError:
        print("Error: Please enter a numric value.")

    except InvalidNumberError as e:

        print("Error:", e)
