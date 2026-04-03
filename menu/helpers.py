"""Shared input helpers for all menu runners."""

from utils.display import Color, colored, error


def get_input(prompt):
    """Get non-empty string input."""
    while True:
        value = input(colored(f"  │ {prompt}: ", Color.GRAY)).strip()
        if value:
            return value
        error("Input cannot be empty. Try again.")


def get_int_input(prompt, min_val=None, max_val=None):
    """Get integer input with optional range."""
    while True:
        try:
            value = int(input(colored(f"  │ {prompt}: ", Color.GRAY)).strip())
            if min_val is not None and value < min_val:
                error(f"Value must be at least {min_val}.")
                continue
            if max_val is not None and value > max_val:
                error(f"Value must be at most {max_val}.")
                continue
            return value
        except ValueError:
            error("Please enter a valid integer.")


def choose_operation():
    """Ask user to choose encrypt or decrypt."""
    print(f"  │")
    print(f"  │  {colored('E', Color.GREEN)} = Encrypt    {colored('D', Color.YELLOW)} = Decrypt")
    while True:
        choice = input(colored("  │ Choose (E/D): ", Color.GRAY)).strip().upper()
        if choice in ("E", "D"):
            return choice
        error("Please enter E or D.")
