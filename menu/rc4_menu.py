"""RC4 Stream Cipher menu runner."""

from ciphers import rc4
from utils.display import info, print_cipher_header, print_result
from menu.helpers import get_input, choose_operation


def run():
    """Interactive RC4 cipher."""
    print_cipher_header("RC4 Stream Cipher", "Stream (KSA + PRGA)")
    info("Ciphertext is displayed as hexadecimal")
    op = choose_operation()

    if op == "E":
        text = get_input("Enter plaintext")
        key = get_input("Enter key")
        result = rc4.encrypt(text, key)
        print_result("Ciphertext (hex)", result)
    else:
        text = get_input("Enter ciphertext (hex)")
        key = get_input("Enter key")
        result = rc4.decrypt(text, key)
        print_result("Plaintext", result)
