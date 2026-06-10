"""
Clipboard Module
"""

import platform
import subprocess


def copy_to_clipboard(password):
    try:
        system = platform.system()

        if system == "Windows":
            subprocess.run(
                ["clip"],
                input=password,
                text=True,
                check=True
            )

        elif system == "Darwin":
            subprocess.run(
                ["pbcopy"],
                input=password,
                text=True,
                check=True
            )

        elif system == "Linux":
            subprocess.run(
                ["xclip", "-selection", "clipboard"],
                input=password,
                text=True,
                check=True
            )

        else:
            print("Clipboard functionality is not supported on this operating system.")
            return

        print("Password copied to clipboard successfully.")

    except FileNotFoundError:
        print("Clipboard utility not found on your system.")

    except subprocess.CalledProcessError:
        print("Failed to copy password to clipboard.")

    except Exception as e:
        print(f"Unexpected error: {e}")