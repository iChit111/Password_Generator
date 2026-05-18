"""
Password Strength Checker Module
=================================
Checks the strength of a given password.

KNOWN ISSUES:
- Issue #5: The strength indicator is incomplete and inaccurate.
  It does not properly evaluate password strength.
"""


def check_strength(password):
    """
    Check the strength of a password.
    
    ISSUE #5: This function has a very basic and flawed implementation.
    - It only checks the length of the password
    - It does not check for uppercase letters
    - It does not check for lowercase letters
    - It does not check for digits
    - It does not check for special characters
    - It does not give a proper Weak/Medium/Strong rating
    - The logic is incomplete and needs significant improvement
    
    Parameters:
        password (str): The password to check
    
    Returns:
        str: Strength description
    """
    # BUG: Only checks length, ignores character variety entirely
    if len(password) < 8:
        return "short password"
    else:
        return "ok password"

    # TODO: Should return "Weak", "Medium", or "Strong"
    # TODO: Should check for uppercase, lowercase, digits, special chars
    # TODO: Should provide detailed feedback on how to improve
