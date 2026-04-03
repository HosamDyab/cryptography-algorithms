"""Monoalphabetic Cipher menu runner."""

from ciphers import monoalphabetic
from utils.display import info, error, print_cipher_header, print_result
from menu.helpers import get_input, choose_operation


def run():
    """Interactive Monoalphabetic cipher."""
    print_cipher_header("Monoalphabetic Cipher", "Substitution (key alphabet)")
    info("Key must be 26-letter permutation (e.g. QWERTYUIOPASDFGHJKLZXCVBNM)")
    op = choose_operation()
    text = get_input("Enter text")
    key = get_input("Enter 26-letter key")

    try:
        if op == "E":
            result = monoalphabetic.encrypt(text, key)
            print_result("Ciphertext", result)
        else:
            result = monoalphabetic.decrypt(text, key)
            print_result("Plaintext", result)
    except ValueError as e:
        error(str(e))
