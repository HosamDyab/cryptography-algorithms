"""RC4 Stream Cipher - generates keystream via KSA + PRGA, XORs with text."""


def _ksa(key):
    """Key Scheduling Algorithm — initialize permutation array S."""
    key_bytes = [ord(c) for c in key]
    key_len = len(key_bytes)

    S = list(range(256))
    j = 0

    for i in range(256):
        j = (j + S[i] + key_bytes[i % key_len]) % 256
        S[i], S[j] = S[j], S[i]

    return S


def _prga(S, length):
    """Pseudo-Random Generation Algorithm — generate keystream bytes."""
    i = 0
    j = 0
    keystream = []

    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        keystream.append(S[(S[i] + S[j]) % 256])

    return keystream


def _to_hex(byte_list):
    """Convert list of ints to hex string."""
    return "".join(format(b, "02X") for b in byte_list)


def _from_hex(hex_string):
    """Convert hex string to list of ints."""
    return [int(hex_string[i:i + 2], 16) for i in range(0, len(hex_string), 2)]


def encrypt(plaintext, key):
    """Encrypt plaintext → hex string."""
    S = _ksa(key)
    plain_bytes = [ord(c) for c in plaintext]
    keystream = _prga(S, len(plain_bytes))

    cipher_bytes = [p ^ k for p, k in zip(plain_bytes, keystream)]
    return _to_hex(cipher_bytes)


def decrypt(ciphertext_hex, key):
    """Decrypt hex string → plaintext."""
    cipher_bytes = _from_hex(ciphertext_hex)

    S = _ksa(key)
    keystream = _prga(S, len(cipher_bytes))

    plain_bytes = [c ^ k for c, k in zip(cipher_bytes, keystream)]
    return "".join(chr(b) for b in plain_bytes)
