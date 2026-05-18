"""
Clipboard Module
=================
Handles copying passwords to the clipboard.

KNOWN ISSUES:
- Issue #6: Copy-to-clipboard does not work correctly on some systems.
"""

import subprocess


def copy_to_clipboard(password):
    """
    Copy the given password to the system clipboard.
    
    ISSUE #6: This function has multiple problems:
    - It uses a hardcoded command that only works on one OS
    - No fallback for different operating systems (Windows, macOS, Linux)
    - No error handling if the clipboard tool is not installed
    - No user feedback on success or failure
    - Uses subprocess incorrectly
    - Does not handle the case where pyperclip or similar libraries could be used
    
    Parameters:
        password (str): The password to copy to clipboard
    """
    # BUG: Only works on Linux with xclip installed
    # BUG: No error handling at all
    # BUG: No fallback for Windows (clip) or macOS (pbcopy)
    # BUG: No user feedback on success/failure
    # BUG: subprocess call is fragile and can crash the program

    subprocess.run(["xclip", "-selection", "clipboard"], input=password)
    print("copied")
