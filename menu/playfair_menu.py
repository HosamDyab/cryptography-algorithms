"""Playfair Cipher menu runner."""

from ciphers import playfair
from utils.display import info, print_cipher_header, print_result, Color, colored
from menu.helpers import get_input, choose_operation


def run():
    """Interactive Playfair cipher."""
    print_cipher_header("Playfair Cipher", "Substitution (5×5 matrix)")
    info("J is merged with I")
    op = choose_operation()
    text = get_input("Enter text")
    key = get_input("Enter keyword")

    # Show matrix option
    show = input(colored("  │ Show key matrix? (y/N): ", Color.GRAY)).strip().lower()
    if show == "y":
        _, matrix_str = playfair.show_matrix(key)
        info("5×5 Key Matrix:")
        print(matrix_str)

    if op == "E":
        result = playfair.encrypt(text, key)
        print_result("Ciphertext", result)
    else:
        result = playfair.decrypt(text, key)
        print_result("Plaintext", result)
