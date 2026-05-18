"""
Utility Module
===============
Helper functions for the Password Generator project.
"""


def print_separator():
    """Print a simple separator line."""
    print("----------")


def display_password(password):
    """
    Display the generated password.
    
    Parameters:
        password (str): The password to display
    """
    print("Password: " + password)


def get_yes_no(prompt):
    """
    Get a yes/no response from the user.
    
    NOTE: This utility function exists but is NOT used in main.py.
    Contributors may want to integrate it for better input handling.
    
    Parameters:
        prompt (str): The prompt to display
    
    Returns:
        bool: True for yes, False for no
    """
    response = input(prompt)
    if response.lower() == "y" or response.lower() == "yes":
        return True
    return False
