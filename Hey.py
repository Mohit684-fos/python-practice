print("hey universe")

"""
Smart Password Strength Checker
Validates a user-provided password against standard security rules
and provides actionable feedback until a strong password is entered.
"""


def check_password_strength(password: str) -> tuple[bool, list[str]]:
    """
    Evaluate password strength based on length and character diversity.

    Args:
        password (str): The password string to validate.

    Returns:
        tuple[bool, list[str]]: A boolean indicating if the password is strong,
                                and a list of missing requirement messages.
    """
    # Initialize validation flags
    has_length = len(password) >= 8
    has_upper = False
    has_lower = False
    has_digit = False

    # Inspect each character to update character-type flags
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True

    # Collect feedback for any unmet security requirements
    missing_rules = []
    if not has_length:
        missing_rules.append("Must be at least 8 characters long")
    if not has_upper:
        missing_rules.append("Add at least one uppercase letter (A-Z)")
    if not has_lower:
        missing_rules.append("Add at least one lowercase letter (a-z)")
    if not has_digit:
        missing_rules.append("Add at least one numeric digit (0-9)")

    is_strong = len(missing_rules) == 0
    return is_strong, missing_rules


def main() -> None:
    """Run the interactive password validation loop."""
    while True:
        password = input("Enter a new password: ")
        is_strong, missing_rules = check_password_strength(password)

        if is_strong:
            print("\nStrong Password! Your password has been accepted.")
            break

        # Display actionable feedback for weak or medium passwords
        strength = "Medium" if len(missing_rules) <= 2 else "Weak"
        print(f"\n{strength} Password. Please fix the following issues:")
        for rule in missing_rules:
            print(f"  - {rule}")
        print()


if __name__ == "__main__":
    main()
