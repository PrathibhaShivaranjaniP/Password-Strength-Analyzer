
import re
from getpass import getpass

COMMON_PASSWORDS = {
    "password", "password123", "123456",
    "12345678", "qwerty", "admin", "abc123"
}

def check_password(password):
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Lowercase letter": bool(re.search(r"[a-z]", password)),
        "Uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Digit": bool(re.search(r"\d", password)),
        "Special character": bool(re.search(r"[^a-zA-Z0-9]", password)),
        "Not a common password": password.lower() not in COMMON_PASSWORDS,
        "No 3 or more repeated characters": not re.search(r"(.)\1{2,}", password)
    }

    score = sum(checks.values())

    if score >= 6 and checks["At least 12 characters"] and checks["Not a common password"] and checks["No 3 or more repeated characters"]:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    print(f"\nPassword Strength: {strength}")
    print(f"Score: {score}/7")

    if score < 7:
        print("\nSuggestions:")
        for rule, passed in checks.items():
            if not passed:
                print(f"- Improve: {rule}")

    else:
        print("Excellent! All security checks passed.")

def main():
    print("=== PASSWORD STRENGTH ANALYZER ===")
    password = getpass("Enter your password: ")
    check_password(password)

if __name__ == "__main__":
    main()
