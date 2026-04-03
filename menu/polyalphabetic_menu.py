"""Polyalphabetic (Vigenère) Cipher menu runner."""

from ciphers import polyalphabetic
from utils.display import print_cipher_header, print_result
from menu.helpers import get_input, choose_operation


def run():
    """Interactive Vigenère cipher."""
    print_cipher_header("Polyalphabetic (Vigenère) Cipher", "Polyalphabetic substitution")
    op = choose_operation()
    text = get_input("Enter text")
    key = get_input("Enter keyword")

    if op == "E":
        result = polyalphabetic.encrypt(text, key)
        print_result("Ciphertext", result)
    else:
        result = polyalphabetic.decrypt(text, key)
        print_result("Plaintext", result)
