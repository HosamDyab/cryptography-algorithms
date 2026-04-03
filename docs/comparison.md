# Algorithm Comparison

## Summary Table

| Algorithm | Category | Key Type | Key Space | Operates On |
|-----------|----------|----------|-----------|-------------|
| Caesar | Substitution | Integer (0–25) | 25 | Single letters |
| Monoalphabetic | Substitution | 26-letter permutation | 26! ≈ 4×10²⁶ | Single letters |
| Playfair | Substitution | Keyword → 5×5 matrix | Large | Letter pairs |
| Vigenère | Substitution | Keyword | Varies by length | Single letters (multi-shift) |
| Row Transposition | Transposition | Keyword | Varies | Letter positions |
| Rail Fence | Transposition | Integer (≥2) | Small | Letter positions |
| RC4 | Stream | String key | 2⁵⁶ to 2²⁰⁴⁸ | Individual bytes |

---

## Security Level (Educational Context)

```
Weakest ──────────────────────────────────────────── Strongest

Caesar → Rail Fence → Monoalphabetic → Vigenère → Playfair → Row Trans → RC4
(25 keys) (few rails)  (freq. analysis) (Kasiski)  (digraph)  (combined)  (stream)
```

> **Note:** All classical ciphers here are for **educational purposes**. For real-world security, use modern algorithms like AES, RSA, or ChaCha20.

---

## Substitution vs. Transposition

| Feature | Substitution | Transposition |
|---------|-------------|---------------|
| **What changes** | Letter identity | Letter position |
| **Original letters present in output** | No | Yes |
| **Frequency preserved** | Yes (for simple ciphers) | Yes |
| **Best combined with** | Transposition | Substitution |
| **Examples** | Caesar, Monoalphabetic, Playfair, Vigenère | Row Transposition, Rail Fence |

---

## Attack Vulnerability

| Algorithm | Brute Force | Frequency Analysis | Pattern Analysis |
|-----------|-------------|-------------------|-----------------|
| Caesar | ✅ Easy (25 keys) | ✅ Easy | ✅ Easy |
| Monoalphabetic | ❌ Too many keys | ✅ Easy | ✅ Moderate |
| Playfair | ❌ Hard | ⚠️ Digraph analysis | ⚠️ Moderate |
| Vigenère | ❌ Hard | ⚠️ Kasiski method | ⚠️ Key length detection |
| Row Transposition | ⚠️ Moderate | ✅ Letters unchanged | ⚠️ Column count detection |
| Rail Fence | ✅ Easy (few rails) | ✅ Letters unchanged | ✅ Easy |
| RC4 | ❌ Very hard | ❌ Not applicable | ⚠️ Key reuse vulnerability |

---

## When to Use Each

| Use Case | Best Algorithm |
|----------|---------------|
| Teaching basic crypto | Caesar |
| Demonstrating frequency analysis | Monoalphabetic |
| Teaching digraph encryption | Playfair |
| Showing polyalphabetic concept | Vigenère |
| Teaching positional rearrangement | Row Transposition |
| Simplest transposition demo | Rail Fence |
| Teaching stream ciphers & XOR | RC4 |
