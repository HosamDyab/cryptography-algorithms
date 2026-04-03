# Polyalphabetic (Vigenère) Cipher

**Category:** Substitution Cipher (Polyalphabetic)
**File:** `ciphers/substitution/polyalphabetic.py`
**Key:** Keyword string (e.g., "KEY")

---

## Theory

The Vigenère Cipher uses a keyword to apply **different Caesar shifts** to each letter in the plaintext. The key repeats to match the plaintext length.

**Encryption Formula:**

```
Cᵢ = (Pᵢ + Kᵢ) mod 26
```

**Decryption Formula:**

```
Pᵢ = (Cᵢ - Kᵢ) mod 26
```

Where `Kᵢ` is the position of the i-th key letter (A=0, B=1, ..., Z=25).

---

## Example

```
Plaintext:  H  E  L  L  O  W  O  R  L  D
Key repeat: K  E  Y  K  E  Y  K  E  Y  K
Key shift:  10 4  24 10 4  24 10 4  24 10
```

| Plaintext | Position | Key | Shift | Calculation | New Pos | Ciphertext |
|-----------|----------|-----|-------|-------------|---------|------------|
| H | 7 | K | 10 | (7+10) mod 26 = 17 | 17 | R |
| E | 4 | E | 4 | (4+4) mod 26 = 8 | 8 | I |
| L | 11 | Y | 24 | (11+24) mod 26 = 9 | 9 | J |
| L | 11 | K | 10 | (11+10) mod 26 = 21 | 21 | V |
| O | 14 | E | 4 | (14+4) mod 26 = 18 | 18 | S |

**Ciphertext: RIJVS...**

Notice the same letter `L` encrypts to different results (`J` and `V`) because different key characters are used.

---

## Code Usage

```python
from ciphers import polyalphabetic

# Encrypt
encrypted = polyalphabetic.encrypt("HELLO WORLD", "KEY")

# Decrypt
decrypted = polyalphabetic.decrypt(encrypted, "KEY")
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, key)` | text, keyword | string | Encrypt with repeating shifts |
| `decrypt(ciphertext, key)` | text, keyword | string | Decrypt with reverse shifts |

---

## Implementation Notes

- Key indexes only advance for alphabetic characters (spaces/punctuation don't consume key characters)
- Key repeats automatically to match plaintext length
- Input is automatically converted to uppercase

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Defeats single-letter frequency analysis | Vulnerable to Kasiski examination |
| Multiple shift values | Key length can be determined |
| Same letter can encrypt to different results | Short keys repeat predictably |
