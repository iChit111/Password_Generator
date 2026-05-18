"""
Clipboard Module
"""

import subprocess


def copy_to_clipboard(password):
    
    # BUG: Only works on Linux with xclip installed
    # BUG: No error handling at all
    # BUG: No fallback for Windows (clip) or macOS (pbcopy)
    # BUG: No user feedback on success/failure
    # BUG: subprocess call is fragile and can crash the program

    subprocess.run(["xclip", "-selection", "clipboard"], input=password)
    print("copied")
