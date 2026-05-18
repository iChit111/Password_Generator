"""
Password Generator Module
"""

import random
import string


def generate_password(length, include_numbers):
    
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
