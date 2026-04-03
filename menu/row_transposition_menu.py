"""Row Transposition Cipher menu runner."""

from ciphers import row_transposition
from utils.display import print_cipher_header, print_result
from menu.helpers import get_input, choose_operation


def run():
    """Interactive Row Transposition cipher."""
    print_cipher_header("Row Transposition Cipher", "Transposition (columnar)")
    op = choose_operation()
    text = get_input("Enter text")
    key = get_input("Enter keyword")

    if op == "E":
        result = row_transposition.encrypt(text, key)
        print_result("Ciphertext", result)
    else:
        result = row_transposition.decrypt(text, key)
        print_result("Plaintext", result)
