"""
Password Generator - Main Entry Point
"""

from generator import generate_password
from clipboard import copy_to_clipboard
from strength import check_strength


def display_menu():
    """
    Display the main menu.
    """
    print("\npassword generator menu")
    print("1 generate password")
    print("2 generate and copy")
    print("3 check strength")
    print("4 exit")
    print("pick option")


def get_password_length():
    while True:
        try:
            length = int(input("Enter password length: "))

            if length <= 0:
                print("Please enter a positive number greater than 0.")
                continue

            return length

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_password_options():
    """Get password customization options from the user."""
    include_numbers = input("Include numbers? (y/n): ").strip().lower()
    include_symbols = input("Include special characters (!@#$%^&*)? (y/n): ").strip().lower()
    return include_numbers, include_symbols


def main():
    """Main function to run the password generator."""
    while True:
        display_menu()
        choice = input(">> ")

        if choice == "1":
            length = get_password_length()
            include_nums, include_syms = get_password_options()
            password = generate_password(length, include_nums, include_syms)
            print("Your password: " + password)

        elif choice == "2":
            length = get_password_length()
            include_nums, include_syms = get_password_options()
            password = generate_password(length, include_nums, include_syms)
            print("Your password: " + password)
            copy_to_clipboard(password)

        elif choice == "3":
            password = input("Enter password to check: ")
            strength, feedback = check_strength(password)
            print(f"Password strength: {strength}")
            print("Feedback: ")
            num = 1
            for suggestion in feedback:
                print(f"{num}. {suggestion}")
                num += 1

        elif choice == "4":
            print("Bye")
            break

        else:
            print("wrong choice")


if __name__ == "__main__":
    main()
