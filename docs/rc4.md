# RC4 Stream Cipher

**Category:** Stream Cipher
**File:** `ciphers/stream/rc4.py`
**Key:** Any string key

---

## Theory

RC4 is a **stream cipher** that generates a pseudo-random keystream and XORs it with the plaintext byte-by-byte. It has two phases:

### Phase 1: Key Scheduling Algorithm (KSA)

Initializes a 256-byte permutation array `S` using the key:

```
S = [0, 1, 2, ..., 255]     ← identity permutation

j = 0
for i = 0 to 255:
    j = (j + S[i] + key[i mod key_length]) mod 256
    swap S[i] and S[j]
```

After KSA, `S` is a pseudo-random permutation of 0–255.

### Phase 2: Pseudo-Random Generation Algorithm (PRGA)

Generates one keystream byte per iteration:

```
i = 0, j = 0

for each plaintext byte:
    i = (i + 1) mod 256
    j = (j + S[i]) mod 256
    swap S[i] and S[j]
    K = S[(S[i] + S[j]) mod 256]    ← keystream byte
    ciphertext_byte = plaintext_byte XOR K
```

### Why XOR Works

XOR is its own inverse:
- **Encrypt:** `plaintext XOR keystream = ciphertext`
- **Decrypt:** `ciphertext XOR keystream = plaintext`

Same key + same algorithm → same keystream → reversible.

---

## Example

```
Plaintext: "Hello"     Key: "SECRET"

Step 1 — KSA:
  Initialize S[0..255] as [0,1,2,...,255]
  Shuffle S using key bytes of "SECRET"

Step 2 — PRGA + XOR:

| Char | ASCII | Keystream | XOR | Hex |
|------|-------|-----------|-----|-----|
| H    | 72    | K₁        | 72 ⊕ K₁ | XX |
| e    | 101   | K₂        | 101 ⊕ K₂ | XX |
| l    | 108   | K₃        | 108 ⊕ K₃ | XX |
| l    | 108   | K₄        | 108 ⊕ K₄ | XX |
| o    | 111   | K₅        | 111 ⊕ K₅ | XX |

Ciphertext: hex string (e.g., "D40B001360")
```

---

## Code Usage

```python
from ciphers import rc4

# Encrypt — returns hex string
encrypted = rc4.encrypt("Hello World", "SECRET")
# Example: "D40B00136089EF9B3F5F64"

# Decrypt — takes hex string, returns plaintext
decrypted = rc4.decrypt(encrypted, "SECRET")
# Result: "Hello World"
```

---

## Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `encrypt(plaintext, key)` | text, string key | hex string | Encrypt via XOR with keystream |
| `decrypt(ciphertext_hex, key)` | hex string, key | text | Decrypt via XOR with keystream |

### Internal Helpers

| Helper | Purpose |
|--------|---------|
| `_ksa(key)` | Key Scheduling Algorithm — initializes S array |
| `_prga(S, length)` | Pseudo-Random Generation — produces keystream bytes |
| `_to_hex(byte_list)` | Converts byte list to uppercase hex string |
| `_from_hex(hex_string)` | Converts hex string back to byte list |

---

## Implementation Notes

- Output is uppercase hex (2 hex chars per byte)
- Works with **any character** (not just uppercase letters) — handles full ASCII
- Key can be any string of any length
- Same function logic for encrypt and decrypt (XOR is symmetric)

---

## Strengths & Weaknesses

| Strengths | Weaknesses |
|-----------|-----------|
| Very fast (byte-by-byte) | Vulnerable if key is reused |
| Works on any data (not just text) | Weak key scheduling in early bytes |
| Simple to implement | Not recommended for modern security |
| Variable key length | Known biases in output |
