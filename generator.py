"""
Password Generator Module
"""
import secrets
import string

def generate_password(length, include_numbers, include_symbols=False):
    """
    Generate a cryptographically secure password.
    Uses secrets module instead of random for security.
    Guarantees at least one character from each selected category.
    """
    if length < 4:
        length = 4  # minimum to satisfy all guarantees

    # Build character pool
    pool = string.ascii_letters  # upper + lower both
    guaranteed = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
    ]

    if include_numbers == "y":
        pool += string.digits
        guaranteed.append(secrets.choice(string.digits))

    if include_symbols == "y":
        pool += string.punctuation
        guaranteed.append(secrets.choice(string.punctuation))

    # Fill remaining slots
    remaining = [secrets.choice(pool) for _ in range(length - len(guaranteed))]

    # Shuffle so guaranteed chars aren't always at the start
    password_chars = guaranteed + remaining
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)