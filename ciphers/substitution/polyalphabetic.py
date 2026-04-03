"""Polyalphabetic (Vigenère) Cipher - different shift per letter position."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encrypt(plaintext, key):
    """Encrypt using repeating keyword shifts."""
    key = key.upper()
    result = []
    ki = 0  # key index

    for char in plaintext.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[ki % len(key)])
            pos = ALPHABET.index(char)
            result.append(ALPHABET[(pos + shift) % 26])
            ki += 1
        else:
            result.append(char)

    return "".join(result)


def decrypt(ciphertext, key):
    """Decrypt by reversing the keyword shifts."""
    key = key.upper()
    result = []
    ki = 0

    for char in ciphertext.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[ki % len(key)])
            pos = ALPHABET.index(char)
            result.append(ALPHABET[(pos - shift) % 26])
            ki += 1
        else:
            result.append(char)

    return "".join(result)
