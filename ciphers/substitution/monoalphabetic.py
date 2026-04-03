"""Monoalphabetic Cipher - each letter maps to a fixed substitute."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _validate_key(key):
    """Check that key is a valid 26-letter permutation."""
    key = key.upper()
    if len(key) != 26:
        raise ValueError("Key must be exactly 26 letters.")
    if sorted(key) != sorted(ALPHABET):
        raise ValueError("Key must contain each letter exactly once.")
    return key


def encrypt(plaintext, key):
    """Encrypt: replace each letter using the substitution key."""
    key = _validate_key(key)
    result = []

    for char in plaintext.upper():
        if char in ALPHABET:
            pos = ALPHABET.index(char)
            result.append(key[pos])
        else:
            result.append(char)

    return "".join(result)


def decrypt(ciphertext, key):
    """Decrypt: reverse-map each letter back using the key."""
    key = _validate_key(key)
    result = []

    for char in ciphertext.upper():
        if char in key:
            pos = key.index(char)
            result.append(ALPHABET[pos])
        else:
            result.append(char)

    return "".join(result)
