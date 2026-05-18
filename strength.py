"""
Password Strength Checker Module
=================================
Checks the strength of a given password.
"""


def check_strength(password):
    """
    Check the strength of a password.
    
    """
    # BUG: Only checks length, ignores character variety entirely
    if len(password) < 8:
        return "short password"
    else:
        return "ok password"

    # TODO: Should return "Weak", "Medium", or "Strong"
    # TODO: Should check for uppercase, lowercase, digits, special chars
    # TODO: Should provide detailed feedback on how to improve
