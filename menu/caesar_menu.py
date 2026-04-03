"""Caesar Cipher menu runner."""

from ciphers import caesar
from utils.display import (
    Color, colored, info, print_cipher_header, print_result, print_table,
)
from menu.helpers import get_input, get_int_input, choose_operation


def run():
    """Interactive Caesar cipher."""
    print_cipher_header("Caesar Cipher", "Substitution (shift)")
    op = choose_operation()
    text = get_input("Enter text")
    shift = get_int_input("Enter shift", min_val=0, max_val=25)

    if op == "E":
        result = caesar.encrypt(text, shift)
        print_result("Ciphertext", result)
    else:
        result = caesar.decrypt(text, shift)
        print_result("Plaintext", result)

        # Offer brute force
        choice = input(colored("  │ Run brute force? (y/N): ", Color.GRAY)).strip().lower()
        if choice == "y":
            info("Brute force — all 26 shifts:")
            rows = [[str(s), d] for s, d in caesar.brute_force(text)]
            print_table(["Shift", "Result"], rows)
