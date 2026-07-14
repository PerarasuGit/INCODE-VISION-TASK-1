"""
===============================================================
                PASSWORD STRENGTH CHECKER
---------------------------------------------------------------
Author      : Perarasu S
Project     : InCode Vision Cybersecurity Internship
Description : Password Strength Analysis Tool
Version     : 1.0
===============================================================
"""

import re

# -------------------------------------------------------------
# Common Weak Password List
# -------------------------------------------------------------

COMMON_PASSWORDS = [
    "password",
    "password123",
    "admin",
    "admin123",
    "qwerty",
    "123456",
    "12345678",
    "welcome",
    "letmein",
    "abc123"
]


# -------------------------------------------------------------
# Password Strength Evaluation
# -------------------------------------------------------------

def evaluate_password(password):

    score = 0
    suggestions = []
    analysis = {}

    # Length Check

    length = len(password)
    analysis["Length"] = length

    if length >= 16:
        score += 3
    elif length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        suggestions.append(
            "Increase password length to at least 12 characters."
        )

    # Uppercase

    uppercase = bool(re.search(r"[A-Z]", password))
    analysis["Uppercase"] = uppercase

    if uppercase:
        score += 1
    else:
        suggestions.append(
            "Include at least one uppercase letter."
        )

    # Lowercase

    lowercase = bool(re.search(r"[a-z]", password))
    analysis["Lowercase"] = lowercase

    if lowercase:
        score += 1
    else:
        suggestions.append(
            "Include at least one lowercase letter."
        )

    # Numbers

    numbers = bool(re.search(r"\d", password))
    analysis["Numbers"] = numbers

    if numbers:
        score += 1
    else:
        suggestions.append(
            "Include at least one numeric digit."
        )

    # Special Characters

    special = bool(
        re.search(r"[!@#$%^&*()_\-+=<>?/{}\[\]|:;.,~`]", password)
    )

    analysis["Special Characters"] = special

    if special:
        score += 1
    else:
        suggestions.append(
            "Include at least one special character."
        )

    # Common Password Check

    common = password.lower() in COMMON_PASSWORDS

    analysis["Common Password"] = common

    if common:
        score -= 2
        suggestions.append(
            "Avoid common passwords that are easily guessed."
        )

    # Consecutive Characters

    if re.search(r"(.)\1\1", password):
        score -= 1
        suggestions.append(
            "Avoid repeated consecutive characters."
        )

    # Entropy Estimation

    charset = 0

    if uppercase:
        charset += 26

    if lowercase:
        charset += 26

    if numbers:
        charset += 10

    if special:
        charset += 32

    entropy = length * (charset.bit_length())

    analysis["Entropy"] = entropy

    # Classification

    if score <= 3:
        strength = "WEAK"
        risk = "HIGH"

    elif score <= 6:
        strength = "MEDIUM"
        risk = "MEDIUM"

    else:
        strength = "STRONG"
        risk = "LOW"

    return analysis, score, strength, risk, suggestions


# -------------------------------------------------------------
# Display Report
# -------------------------------------------------------------

def display_report(password):

    analysis, score, strength, risk, suggestions = evaluate_password(
        password
    )

    print("\n")
    print("=" * 65)
    print("             PASSWORD SECURITY ANALYSIS REPORT")
    print("=" * 65)

    print(f"Password Length               : {analysis['Length']}")

    print(
        f"Contains Uppercase Letters    : {'Yes' if analysis['Uppercase'] else 'No'}"
    )

    print(
        f"Contains Lowercase Letters    : {'Yes' if analysis['Lowercase'] else 'No'}"
    )

    print(
        f"Contains Numbers              : {'Yes' if analysis['Numbers'] else 'No'}"
    )

    print(
        f"Contains Special Characters   : {'Yes' if analysis['Special Characters'] else 'No'}"
    )

    print(
        f"Common Password Detected      : {'Yes' if analysis['Common Password'] else 'No'}"
    )

    print(f"Estimated Entropy Score       : {analysis['Entropy']}")

    print("-" * 65)

    print(f"Security Score                : {score}/7")

    print(f"Password Strength             : {strength}")

    print(f"Risk Level                    : {risk}")

    print("-" * 65)

    if suggestions:

        print("Security Recommendations:\n")

        for item in suggestions:
            print("•", item)

    else:

        print("Excellent!")

        print("Your password follows recommended security practices.")

    print("=" * 65)


# -------------------------------------------------------------
# Main Program
# -------------------------------------------------------------

def main():

    print("=" * 65)
    print("             PASSWORD STRENGTH CHECKER")
    print("=" * 65)

    password = input("\nEnter Password: ")

    if len(password.strip()) == 0:

        print("\nPassword cannot be empty.")

        return

    display_report(password)

    print("\nAnalysis Completed Successfully.")


# -------------------------------------------------------------

if __name__ == "__main__":
    main()