"""
Password Strength Checker Module
=================================
Checks the strength of a given password.
"""


def check_strength(password):
    """
    Check the strength of a password.
    
    """
    if len(password) < 8:
        return "short password", ["Password must be longer than 8 characters."]
    
    feedback = []

    has_special = any(not char.isalnum() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)

    if not has_digit:
        feedback.append("Add a number.")
    if not has_lower:
        feedback.append("Add a lowercase character.")
    if not has_upper:
        feedback.append("Add an uppercase character.")
    if not has_special:
        feedback.append("Add a special character.")

    score = sum([has_special, has_upper, has_lower, has_digit])
    if score < 2:
        strength = "Weak"
    elif score < 4:
        strength = "Medium"
    else:
        strength = "Strong"
        feedback = ["Password is secure"]
    
    return strength, feedback