import re
import random
import string


def check_password_strength(password):

    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        print("❌ Password should be at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        print("❌ Add uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        print("❌ Add lowercase letter")

    # Number
    if re.search(r"[0-9]", password):
        score += 1
    else:
        print("❌ Add number")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        print("❌ Add special character")

    # Strength result
    print("\nPassword Strength:")

    if score <= 2:
        print("Weak Password")
    elif score <= 4:
        print("Medium Password")
    else:
        print("Strong Password")

    # Suggest stronger password
    suggested_password = (
        ''.join(random.choices(string.ascii_letters, k=5))
        + ''.join(random.choices(string.digits, k=2))
        + random.choice("!@#$%")
    )

    print("\nSuggested Strong Password:")
    print(suggested_password)


password = input("Enter Password: ")
check_password_strength(password)