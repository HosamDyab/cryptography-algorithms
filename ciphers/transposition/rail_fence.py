"""Rail Fence Cipher - writes text in zigzag, reads row by row."""


def _zigzag_indices(text_len, num_rails):
    """Generate the rail index for each character position."""
    rail = 0
    direction = 1
    indices = []

    for _ in range(text_len):
        indices.append(rail)

        if rail == 0:
            direction = 1
        elif rail == num_rails - 1:
            direction = -1

        rail += direction

    return indices


def encrypt(plaintext, num_rails):
    """Encrypt using rail fence zigzag pattern."""
    if num_rails < 2:
        raise ValueError("Number of rails must be at least 2.")

    text = plaintext.upper()
    rails = ["" for _ in range(num_rails)]

    # Place each char on its rail
    for i, char in enumerate(text):
        rail_idx = _zigzag_indices(len(text), num_rails)[i]
        rails[rail_idx] += char

    return "".join(rails)


def decrypt(ciphertext, num_rails):
    """Decrypt rail fence cipher."""
    if num_rails < 2:
        raise ValueError("Number of rails must be at least 2.")

    text = ciphertext.upper()
    n = len(text)
    indices = _zigzag_indices(n, num_rails)

    # Count chars per rail
    rail_lengths = [0] * num_rails
    for idx in indices:
        rail_lengths[idx] += 1

    # Split ciphertext into rails
    rails = []
    pos = 0
    for length in rail_lengths:
        rails.append(list(text[pos:pos + length]))
        pos += length

    # Read back in zigzag order
    rail_pos = [0] * num_rails
    result = []
    for idx in indices:
        result.append(rails[idx][rail_pos[idx]])
        rail_pos[idx] += 1

    return "".join(result)
