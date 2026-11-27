class
InvalidAgeError(Exception):
    pass

def register_user(age):
    if age < 0 or age > 120:
        raise
InvalidAgeError("Age must be between 0 and 120.")
    else:
        print("User registered successfully.")

print("\n3. Age Validation")
try:
    redister_user(25)
    register_usar(150)
except InvalidAgeError as e:
    print("Error:", e)