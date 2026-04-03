"""
Computer Security — Cryptography Toolkit
Main interactive menu. Dispatches to individual menu runners.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from menu import (
    caesar_menu,
    monoalphabetic_menu,
    playfair_menu,
    polyalphabetic_menu,
    row_transposition_menu,
    rail_fence_menu,
    rc4_menu,
)
from utils.display import (
    Color, colored, success, error, warning,
    print_banner, print_menu,
)


def main():
    """Main program loop."""
    print_banner()

    algorithms = {
        "1": caesar_menu.run,
        "2": monoalphabetic_menu.run,
        "3": playfair_menu.run,
        "4": polyalphabetic_menu.run,
        "5": row_transposition_menu.run,
        "6": rail_fence_menu.run,
        "7": rc4_menu.run,
    }

    while True:
        print_menu()
        choice = input(colored("  Enter your choice: ", Color.WHITE + Color.BOLD)).strip()

        if choice == "0":
            print()
            success("Goodbye! Stay secure. 🔐")
            print()
            break
        elif choice in algorithms:
            try:
                algorithms[choice]()
            except KeyboardInterrupt:
                print()
                warning("Operation cancelled.")
            except Exception as e:
                error(f"Unexpected error: {e}")
        else:
            error("Invalid choice. Please enter 0-7.")

        print()


if __name__ == "__main__":
    main()
