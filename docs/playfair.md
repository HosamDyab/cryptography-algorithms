# Playfair Cipher

**Category:** Substitution Cipher (Digraph)
**File:** `ciphers/substitution/playfair.py`
**Key:** Keyword → 5×5 matrix

---

## Theory

The Playfair Cipher encrypts **pairs of letters** (digraphs) instead of single letters. It uses a 5×5 matrix built from a keyword.

### Matrix Construction

1. Write the keyword letters first (skip duplicates)
2. Fill remaining cells with unused letters
3. `J` is merged into `I` (25 letters → 5×5 grid)

**Example matrix with keyword "MONARCHY":**

```
┌───┬───┬───┬───┬───┐
│ M │ O │ N │ A │ R │
├───┼───┼───┼───┼───┤
│ C │ H │ Y │ B │ D │
├───┼───┼───┼───┼───┤
│ E │ F │ G │ I │ K │
├───┼───┼───┼───┼───┤
│ L │ P │ Q │ S │ T │
├───┼───┼───┼───┼───┤
│ U │ V │ W │ X │ Z │
└───┴───┴───┴───┴───┘
```

### Text Preparation

1. Convert to uppercase, replace J → I
2. Split into pairs (digraphs)
3. If both letters in a pair are the same, insert `X` between them
4. If odd number of letters, pad with `X`

```
"HELLO" → "HE", "LX", "LO"   (LL splits into L,X then L,O)
```

### Three Encryption Rules

| Rule | Condition | Action |
|------|-----------|--------|
| **Same Row** | Both letters on same row | Shift each **right** by 1 (wrap around) |
| **Same Column** | Both letters in same column | Shift each **down** by 1 (wrap around) |
| **Rectangle** | Different row & column | **Swap columns** (stay on same row) |

For **decryption**, reverse the direction: shift left/up instead of right/down.

---

## Example

```
Keyword: MONARCHY
Plaintext: "HELLO" → digraphs: "HE", "LX", "LO"

Step 1: HE
  H is at (row 1, col 1)
  E is at (row 2, col 0)
  → Rectangle rule → swap columns
  → C (row 1, col 0) + F (row 2, col 1)
  Result: CF

Step 2: LX
  L is at (row 3, col 0)
  X is at (row 4, col 3)
  → Rectangle rule → swap columns
  → S (row 3, col 3) + U (row 4, col 0)
  Result: SU

Step 3: LO
  L is at (row 3, col 0)
  O is at (row 0, col 1)
  → Rectangle rule → swap columns
  → P (row 3, col 1) + M (row 0, col 0)
  Result: PM

Ciphertext: "CFSUPM"
```

---

## Code Usage

```python
from ciphers import playfair

# Encrypt
encrypted = playfair.encrypt("HELLO", "MONARCHY")

# Decrypt
decrypted = playfair.decrypt(encrypted, "MONARCHY")

# Display the 5×5 key matrix
matrix, display_string = playfair.show_matrix("MONARCHY")
print(display_string)
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, key)` | text, keyword | string | Encrypt using Playfair rules |
| `decrypt(ciphertext, key)` | text, keyword | string | Decrypt using Playfair rules |
| `show_matrix(key)` | keyword | (matrix, string) | Display the 5×5 key matrix |

### Internal Helpers

| Helper | Purpose |
|--------|---------|
| `_build_matrix(key)` | Constructs the 5×5 grid |
| `_find_pos(matrix, char)` | Locates a letter's row and column |
| `_prepare_text(text)` | Splits text into digraphs |
| `_process_pair(matrix, ch1, ch2, direction)` | Applies the 3 Playfair rules |

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Encrypts pairs → hides single-letter frequency | Digraph frequency can still be analyzed |
| Harder to break than monoalphabetic | J and I are merged |
| Small key to remember | Filler characters (X) can be guessed |
