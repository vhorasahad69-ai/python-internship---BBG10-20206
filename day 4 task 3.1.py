def safe_division (a,b):
    try:

        retturn a / b

    except zeroDivisionError:
        print("Error: Cannot divide by zero.")

    except TypeError:
        print("Error:please enter valiod number.")

print("1. Safe Division")
print(safe_division(10,2))
print(safe_division(10,0))
print(safe_division(10,"a"))