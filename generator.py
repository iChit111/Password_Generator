"""
Password Generator Module
==========================
Contains the password generation logic.

KNOWN ISSUES:
- Issue #1: Weak password logic - passwords are predictable
- Issue #2: No special character support
"""

import random
import string


def generate_password(length, include_numbers):
    """
    Generate a password of given length.
    
    ISSUE #1: The password generation logic is weak and predictable.
    - It uses random.choice() instead of secrets module
    - It does not guarantee at least one character from each category
    - Passwords can end up being all lowercase letters
    - The randomness is not cryptographically secure
    
    ISSUE #2: There is no support for special characters.
    Only lowercase letters and optionally digits are used.
    
    Parameters:
        length (int): Length of the password
        include_numbers (str): 'y' or 'n' to include numbers
    
    Returns:
        str: Generated password
    """
    # BUG: Only using lowercase letters - very weak!
    characters = string.ascii_lowercase

    if include_numbers == "y":
        characters += string.digits

    # BUG: No special characters are ever added
    # BUG: No uppercase letters included
    # BUG: Using random instead of secrets (not cryptographically secure)
    # BUG: No guarantee of character variety in the result

    password = ""
    for i in range(length):
        password += random.choice(characters)

    return password
