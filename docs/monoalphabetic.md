# Monoalphabetic Cipher (شيفرة أحادية الأبجدية)

**Category:** Substitution Cipher
**File:** `ciphers/substitution/monoalphabetic.py`
**Key:** 26-letter permutation of the alphabet

---

## Theory

A Monoalphabetic Cipher substitutes each letter with another letter from a scrambled alphabet. Unlike Caesar (which shifts uniformly), this uses a completely random mapping.

```
Standard: A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Key:      Q W E R T Y U I O P A S D F G H J K L Z X C V B N M
```

Every `A` becomes `Q`, every `B` becomes `W`, and so on.

---

## Example

```
Key:       QWERTYUIOPASDFGHJKLZXCVBNM

Plaintext: H E L L O
Mapping:   H→I, E→T, L→S, L→S, O→G
Ciphertext: I T S S G
```

| Plaintext | Position | Key[Position] | Ciphertext |
|-----------|----------|---------------|------------|
| H | 7 | I | I |
| E | 4 | T | T |
| L | 11 | S | S |
| L | 11 | S | S |
| O | 14 | G | G |

---

## Code Usage

```python
from ciphers import monoalphabetic

key = "QWERTYUIOPASDFGHJKLZXCVBNM"

# Encrypt
encrypted = monoalphabetic.encrypt("HELLO", key)
# Result: "ITSSG"

# Decrypt
decrypted = monoalphabetic.decrypt("ITSSG", key)
# Result: "HELLO"
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, key)` | text, 26-letter key | string | Substitute using key |
| `decrypt(ciphertext, key)` | text, 26-letter key | string | Reverse substitute |

---

## Implementation Notes

- Key is validated: must be exactly 26 unique letters
- Raises `ValueError` if key is invalid (wrong length or missing letters)
- Non-alphabetic characters are preserved unchanged
- Input is automatically converted to uppercase

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| 26! ≈ 4×10²⁶ possible keys | Vulnerable to frequency analysis |
| Much harder to brute force than Caesar | Letter patterns are preserved |
| Simple one-to-one mapping | Each letter always maps to same substitute |
