"""Row Transposition Cipher - rearranges columns by keyword order."""


def _get_column_order(key):
    """
    Derive column read-order from the keyword.
    Example: "HACK" → H=3, A=1, C=2, K=4 → order = [2, 0, 1, 3]
    """
    key = key.upper()
    # Sort letters alphabetically, keeping original indices
    sorted_pairs = sorted(enumerate(key), key=lambda x: x[1])

    order = [0] * len(key)
    for rank, (orig_idx, _) in enumerate(sorted_pairs):
        order[orig_idx] = rank

    return order


def encrypt(plaintext, key):
    """Encrypt using columnar transposition."""
    key = key.upper()
    num_cols = len(key)
    order = _get_column_order(key)

    # Clean text and pad
    text = plaintext.upper().replace(" ", "")
    while len(text) % num_cols != 0:
        text += "X"

    # Build grid row by row
    num_rows = len(text) // num_cols
    grid = []
    for r in range(num_rows):
        row = list(text[r * num_cols:(r + 1) * num_cols])
        grid.append(row)

    # Read columns in key order
    result = []
    for rank in range(num_cols):
        col = order.index(rank)
        for r in range(num_rows):
            result.append(grid[r][col])

    return "".join(result)


def decrypt(ciphertext, key):
    """Decrypt columnar transposition."""
    key = key.upper()
    num_cols = len(key)
    order = _get_column_order(key)

    text = ciphertext.upper()
    num_rows = len(text) // num_cols

    # Fill columns in key order
    grid = [[""] * num_cols for _ in range(num_rows)]
    idx = 0
    for rank in range(num_cols):
        col = order.index(rank)
        for r in range(num_rows):
            grid[r][col] = text[idx]
            idx += 1

    # Read row by row
    result = []
    for r in range(num_rows):
        for c in range(num_cols):
            result.append(grid[r][c])

    return "".join(result)
