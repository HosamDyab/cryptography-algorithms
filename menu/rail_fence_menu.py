"""Rail Fence Cipher menu runner."""

from ciphers import rail_fence
from utils.display import print_cipher_header, print_result
from menu.helpers import get_input, get_int_input, choose_operation


def run():
    """Interactive Rail Fence cipher."""
    print_cipher_header("Rail Fence Cipher", "Transposition (zigzag)")
    op = choose_operation()
    text = get_input("Enter text")
    num_rails = get_int_input("Enter number of rails", min_val=2, max_val=20)

    if op == "E":
        result = rail_fence.encrypt(text, num_rails)
        print_result("Ciphertext", result)
    else:
        result = rail_fence.decrypt(text, num_rails)
        print_result("Plaintext", result)
