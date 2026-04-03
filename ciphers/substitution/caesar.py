"""Caesar Cipher - shifts each letter by a fixed amount."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encrypt(plaintext, shift):
    """Encrypt by shifting each letter forward by 'shift' positions."""
    shift = shift % 26
    result = []

    for char in plaintext.upper():
        if char in ALPHABET:
            old_pos = ALPHABET.index(char)
            new_pos = (old_pos + shift) % 26
            result.append(ALPHABET[new_pos])
        else:
            result.append(char)

    return "".join(result)


def decrypt(ciphertext, shift):
    """Decrypt by shifting each letter backward."""
    return encrypt(ciphertext, 26 - shift)


def brute_force(ciphertext):
    """Try all 26 shifts. Returns list of (shift, text) tuples."""
    results = []
    for shift in range(26):
        results.append((shift, decrypt(ciphertext, shift)))
    return results
