# Rail Fence Cipher

**Category:** Transposition Cipher
**File:** `ciphers/transposition/rail_fence.py`
**Key:** Number of rails (integer ≥ 2)

---

## Theory

The Rail Fence Cipher writes the plaintext in a **zigzag pattern** across a number of "rails" (rows), then reads each rail left-to-right to produce the ciphertext.

---

## Example

```
Plaintext: "HELLO WORLD"    Rails: 3

Write in zigzag:

Rail 0: H . . . O . . . L .
Rail 1: . E . L . _ . O . D
Rail 2: . . L . . . W . . .

Visually:
  H           O           L
    E       L       _   O       D
      L           W

Read each rail:
  Rail 0: H, O, L
  Rail 1: E, L,  , O, D
  Rail 2: L, W

Ciphertext: "HOL EL ODLW"
```

### Decryption Process

1. Calculate how many characters go on each rail
2. Split ciphertext into rails using those lengths
3. Read back in zigzag order

---

## Code Usage

```python
from ciphers import rail_fence

# Encrypt
encrypted = rail_fence.encrypt("HELLO WORLD", 3)

# Decrypt
decrypted = rail_fence.decrypt(encrypted, 3)
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, num_rails)` | text, int (≥2) | string | Zigzag then read rows |
| `decrypt(ciphertext, num_rails)` | text, int (≥2) | string | Reverse the zigzag |

### Internal Helpers

| Helper | Purpose |
|--------|---------|
| `_zigzag_indices(text_len, num_rails)` | Generates which rail each character position belongs to |

---

## Implementation Notes

- Minimum 2 rails required (raises `ValueError` otherwise)
- All characters including spaces are preserved in the zigzag
- The `_zigzag_indices` helper precomputes the full rail pattern once, making both encrypt and decrypt use the same logic

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Very easy to implement | Very few possible keys (n-1 choices) |
| Visual pattern is intuitive | Easy to break by trying all rail counts |
| Preserves all original characters | No substitution — just reordering |
