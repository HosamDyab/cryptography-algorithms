# Row Transposition Cipher

**Category:** Transposition Cipher
**File:** `ciphers/transposition/row_transposition.py`
**Key:** Keyword string (e.g., "HACK")

---

## Theory

The Row Transposition Cipher writes the plaintext into a grid **row by row**, then reads it **column by column** in an order defined by sorting the keyword alphabetically.

### Steps

1. Determine column order by sorting keyword letters alphabetically
2. Write plaintext into rows of the grid
3. Pad with `X` if the last row is incomplete
4. Read columns in alphabetical key order

---

## Example

```
Keyword: HACK
Column order: A=1st, C=2nd, H=3rd, K=4th

Plaintext: "HELLOWORLD" (spaces removed)
Padded:    "HELLOWORLDXX" (12 chars = 3 rows × 4 cols)

Grid:
     H(3)  A(1)  C(2)  K(4)
    ┌─────┬─────┬─────┬─────┐
    │  H  │  E  │  L  │  L  │
    │  O  │  W  │  O  │  R  │
    │  L  │  D  │  X  │  X  │
    └─────┴─────┴─────┴─────┘

Read in alphabetical order of keyword:
  Column A (rank 0): E, W, D
  Column C (rank 1): L, O, X
  Column H (rank 2): H, O, L
  Column K (rank 3): L, R, X

Ciphertext: "EWDLOXHOLRX"
```

---

## Code Usage

```python
from ciphers import row_transposition

# Encrypt
encrypted = row_transposition.encrypt("HELLO WORLD", "HACK")

# Decrypt
decrypted = row_transposition.decrypt(encrypted, "HACK")
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, key)` | text, keyword | string | Columnar transposition |
| `decrypt(ciphertext, key)` | text, keyword | string | Reverse transposition |

### Internal Helpers

| Helper | Purpose |
|--------|---------|
| `_get_column_order(key)` | Derives column read order from keyword (alphabetical sort) |

---

## Implementation Notes

- Spaces are removed before encryption
- Text is padded with `X` to fill incomplete rows
- Uses stable sort to handle duplicate letters in the key
- Column order is derived by ranking keyword letters alphabetically

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Letters themselves don't change | Frequency analysis still applies |
| Multiple transpositions increase security | Key length = number of columns |
| Can combine with substitution ciphers | Pattern analysis can reveal key length |
