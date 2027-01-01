print("hey universe")

"""
Smart Password Strength Checke.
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
    # Initialize validation 
    has_length = len(password) >= 8
    has_upper = False
    has_lower = False
    has_digit = False

    # Inspect each character and update 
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
#this password program is completed 

# form here ther is new type of program get started 
# new practice topic ( i/o related)
# from this code we Store the highest random integer in highscore.txt 
import random

def game():
    print("You are playing the game:")
    score = random.randint(1, 63)
    
    # Fetch the highscore
    with open("highscore.txt") as f:
        highscore = f.read().strip()
        if highscore != "":
            highscore = int(highscore)
        else:
            highscore = 0

    print(f"Your score: {score}")
    
    if score > highscore:
        # Write the new high score in file
        with open("highscore.txt", "w") as f:
            f.write(str(score)) # str is important here 
            
    return score

game()
