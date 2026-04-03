"""Quick demo of all 7 algorithms with sample inputs."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ciphers import caesar, monoalphabetic, playfair, polyalphabetic
from ciphers import row_transposition, rail_fence, rc4
from utils.display import Color, colored, bold, info, print_table, print_banner


def separator(title):
    print()
    print(colored(f"  {'─' * 50}", Color.GRAY))
    print(bold(colored(f"  {title}", Color.CYAN)))
    print(colored(f"  {'─' * 50}", Color.GRAY))


def main():
    print_banner()
    print(bold(colored("\n  ═══  ALGORITHM DEMONSTRATION  ═══\n", Color.MAGENTA)))

    # 1. Caesar
    separator("1. CAESAR CIPHER")
    enc = caesar.encrypt("HELLO WORLD", 3)
    dec = caesar.decrypt(enc, 3)
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Shift", "3"],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 2. Monoalphabetic
    separator("2. MONOALPHABETIC CIPHER")
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    enc = monoalphabetic.encrypt("HELLO WORLD", key)
    dec = monoalphabetic.decrypt(enc, key)
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Key", key],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 3. Playfair
    separator("3. PLAYFAIR CIPHER")
    _, matrix_str = playfair.show_matrix("MONARCHY")
    info("Key Matrix (MONARCHY):")
    print(matrix_str)
    enc = playfair.encrypt("HELLO WORLD", "MONARCHY")
    dec = playfair.decrypt(enc, "MONARCHY")
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Keyword", "MONARCHY"],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 4. Polyalphabetic (Vigenère)
    separator("4. POLYALPHABETIC (VIGENERE) CIPHER")
    enc = polyalphabetic.encrypt("HELLO WORLD", "KEY")
    dec = polyalphabetic.decrypt(enc, "KEY")
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Keyword", "KEY"],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 5. Row Transposition
    separator("5. ROW TRANSPOSITION CIPHER")
    enc = row_transposition.encrypt("HELLO WORLD", "HACK")
    dec = row_transposition.decrypt(enc, "HACK")
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Keyword", "HACK"],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 6. Rail Fence
    separator("6. RAIL FENCE CIPHER")
    enc = rail_fence.encrypt("HELLO WORLD", 3)
    dec = rail_fence.decrypt(enc, 3)
    print_table(["Step", "Value"], [
        ["Plaintext", "HELLO WORLD"],
        ["Rails", "3"],
        ["Encrypted", enc],
        ["Decrypted", dec],
    ])

    # 7. RC4
    separator("7. RC4 STREAM CIPHER")
    enc = rc4.encrypt("Hello World", "SECRET")
    dec = rc4.decrypt(enc, "SECRET")
    print_table(["Step", "Value"], [
        ["Plaintext", "Hello World"],
        ["Key", "SECRET"],
        ["Encrypted (hex)", enc],
        ["Decrypted", dec],
    ])

    print()
    print(colored("  ═" * 25, Color.BLUE))
    print(bold(colored("  All 7 algorithms demonstrated successfully! ✓", Color.GREEN)))
    print(colored("  ═" * 25, Color.BLUE))
    print()


if __name__ == "__main__":
    main()
