"""Playfair Cipher - encrypts letter pairs using a 5x5 key matrix."""


# ── Matrix helpers ────────────────────────────────────────────────

def _build_matrix(key):
    """Build 5x5 matrix from keyword. J is merged with I."""
    key = key.upper().replace("J", "I")
    seen = []

    for ch in key:
        if ch.isalpha() and ch not in seen:
            seen.append(ch)

    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":   # no J
        if ch not in seen:
            seen.append(ch)

    # Split into 5 rows of 5
    return [seen[i * 5:(i + 1) * 5] for i in range(5)]


def _find_pos(matrix, char):
    """Return (row, col) of char in the matrix."""
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return None, None


# ── Text preparation ──────────────────────────────────────────────

def _prepare_text(text):
    """
    Prepare text for Playfair:
    - uppercase, replace J→I, keep only letters
    - split into digraphs (insert X between duplicates, pad if odd)
    """
    text = text.upper().replace("J", "I")
    text = "".join(ch for ch in text if ch.isalpha())

    digraphs = []
    i = 0
    while i < len(text):
        first = text[i]

        if i + 1 < len(text):
            second = text[i + 1]
            if first == second:
                digraphs.append(first + "X")
                i += 1
            else:
                digraphs.append(first + second)
                i += 2
        else:
            digraphs.append(first + "X")
            i += 1

    return digraphs


# ── Pair processing ───────────────────────────────────────────────

def _process_pair(matrix, ch1, ch2, direction):
    """
    Encrypt or decrypt one pair.
    direction: +1 for encrypt, -1 for decrypt
    """
    r1, c1 = _find_pos(matrix, ch1)
    r2, c2 = _find_pos(matrix, ch2)

    if r1 == r2:
        # Same row → shift columns
        return matrix[r1][(c1 + direction) % 5] + matrix[r2][(c2 + direction) % 5]

    if c1 == c2:
        # Same column → shift rows
        return matrix[(r1 + direction) % 5][c1] + matrix[(r2 + direction) % 5][c2]

    # Rectangle → swap columns
    return matrix[r1][c2] + matrix[r2][c1]


# ── Public API ────────────────────────────────────────────────────

def encrypt(plaintext, key):
    """Encrypt plaintext using Playfair cipher."""
    matrix = _build_matrix(key)
    pairs = _prepare_text(plaintext)

    result = []
    for pair in pairs:
        result.append(_process_pair(matrix, pair[0], pair[1], +1))

    return "".join(result)


def decrypt(ciphertext, key):
    """Decrypt ciphertext using Playfair cipher."""
    matrix = _build_matrix(key)

    text = ciphertext.upper().replace("J", "I")
    text = "".join(ch for ch in text if ch.isalpha())
    pairs = [text[i:i + 2] for i in range(0, len(text), 2)]

    result = []
    for pair in pairs:
        result.append(_process_pair(matrix, pair[0], pair[1], -1))

    return "".join(result)


def show_matrix(key):
    """Return (matrix, formatted_string) for display."""
    matrix = _build_matrix(key)
    lines = ["    ┌───┬───┬───┬───┬───┐"]
    for i, row in enumerate(matrix):
        lines.append("    │ " + " │ ".join(row) + " │")
        if i < 4:
            lines.append("    ├───┼───┼───┼───┼───┤")
    lines.append("    └───┴───┴───┴───┴───┘")
    return matrix, "\n".join(lines)
