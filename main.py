"""
Password Generator - Main Entry Point
======================================
A simple Python-based Password Generator application.

KNOWN ISSUES (Open Source Contributions Welcome):
- Issue #1: Fix Weak Password Logic
- Issue #2: Add Special Character Support
- Issue #3: Improve CLI/Menu Design
- Issue #4: Fix Length Validation Bug
- Issue #5: Add Password Strength Indicator
- Issue #6: Fix Copy Password Feature
"""

from generator import generate_password
from clipboard import copy_to_clipboard
from strength import check_strength


def display_menu():
    """
    Display the main menu.
    
    ISSUE #3: The menu layout is confusing and hard to read.
    The interface needs to be cleaner and easier to use.
    """
    print("password generator menu")
    print("1 generate password")
    print("2 generate and copy")
    print("3 check strength")
    print("4 exit")
    print("pick option")


def get_password_length():
    """
    Get password length from user.
    
    ISSUE #4: This function crashes when the user enters
    invalid input (e.g., letters, negative numbers, zero).
    No proper input validation is implemented.
    """
    length = int(input("Enter password length: "))
    return length


def get_password_options():
    """
    Get password customization options from the user.
    
    ISSUE #2: There is no option to include special characters
    like @, #, %, &, etc. Only letters and numbers are supported.
    """
    include_numbers = input("Include numbers? (y/n): ")
    # No option for special characters exists
    return include_numbers


def main():
    """Main function to run the password generator."""
    while True:
        display_menu()
        choice = input(">> ")

        if choice == "1":
            length = get_password_length()
            include_nums = get_password_options()
            password = generate_password(length, include_nums)
            print("Your password: " + password)

        elif choice == "2":
            length = get_password_length()
            include_nums = get_password_options()
            password = generate_password(length, include_nums)
            print("Your password: " + password)
            copy_to_clipboard(password)

        elif choice == "3":
            password = input("Enter password to check: ")
            result = check_strength(password)
            print(result)

        elif choice == "4":
            print("Bye")
            break

        else:
            print("wrong choice")


if __name__ == "__main__":
    main()
