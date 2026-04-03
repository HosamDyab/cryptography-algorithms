# Caesar Cipher (شيفرة قيصر)

**Category:** Substitution Cipher
**File:** `ciphers/substitution/caesar.py`
**Key:** Integer shift value (0–25)

---

## Theory

The Caesar Cipher is the simplest substitution cipher. Each letter in the plaintext is replaced by a letter a fixed number of positions further in the alphabet.

**Encryption Formula:**

```
C = (P + K) mod 26
```

**Decryption Formula:**

```
P = (C - K) mod 26
```

Where:
- `P` = position of plaintext letter (A=0, B=1, ..., Z=25)
- `C` = position of ciphertext letter
- `K` = shift key (0–25)

---

## Example

```
Plaintext:  H  E  L  L  O
Position:   7  4  11 11 14
Shift +3:   10 7  14 14 17
Ciphertext: K  H  O  O  R
```

| Plaintext | Position | + Shift (3) | New Position | Ciphertext |
|-----------|----------|-------------|-------------|------------|
| H | 7 | 7 + 3 = 10 | 10 | K |
| E | 4 | 4 + 3 = 7 | 7 | H |
| L | 11 | 11 + 3 = 14 | 14 | O |
| L | 11 | 11 + 3 = 14 | 14 | O |
| O | 14 | 14 + 3 = 17 | 17 | R |

---

## Code Usage

```python
from ciphers import caesar

# Encrypt
encrypted = caesar.encrypt("HELLO WORLD", 3)
# Result: "KHOOR ZRUOG"

# Decrypt
decrypted = caesar.decrypt("KHOOR ZRUOG", 3)
# Result: "HELLO WORLD"

# Brute Force — try all 26 possible shifts
results = caesar.brute_force("KHOOR")
for shift, text in results:
    print(f"Shift {shift}: {text}")
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, shift)` | text, int (0–25) | string | Shift letters forward |
| `decrypt(ciphertext, shift)` | text, int (0–25) | string | Shift letters backward |
| `brute_force(ciphertext)` | text | list of (shift, text) | Try all 26 shifts |

---

## Implementation Notes

- Non-alphabetic characters (spaces, numbers, punctuation) are preserved unchanged
- Input is automatically converted to uppercase
- Shift wraps around using `mod 26`
- Decryption reuses encrypt with inverse shift: `encrypt(text, 26 - shift)`

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Very simple to implement | Only 25 possible keys |
| Easy to understand | Easily broken by brute force |
| Fast encryption/decryption | Frequency analysis reveals the key |
