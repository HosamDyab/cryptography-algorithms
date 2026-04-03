# Computer Security — Cryptography Toolkit

A professional Python implementation of 7 cryptographic algorithms, built from scratch with **zero external dependencies**.

## 🚀 Quick Start

```bash
python main.py        # Interactive menu
python examples.py    # Quick demo of all algorithms
python test_all.py    # Run tests
```

## 📁 Project Structure

```
Computer Security/
├── main.py                              # Interactive menu (slim dispatcher)
├── examples.py                          # Demo all algorithms
├── test_all.py                          # Verification tests
├── README.md
│
├── ciphers/                             # Algorithm implementations
│   ├── substitution/                    # ── Substitution ciphers ──
│   │   ├── caesar.py                    #   encrypt(), decrypt(), brute_force()
│   │   ├── monoalphabetic.py            #   encrypt(), decrypt()
│   │   ├── playfair.py                  #   encrypt(), decrypt(), show_matrix()
│   │   └── polyalphabetic.py            #   encrypt(), decrypt()
│   │
│   ├── transposition/                   # ── Transposition ciphers ──
│   │   ├── row_transposition.py         #   encrypt(), decrypt()
│   │   └── rail_fence.py               #   encrypt(), decrypt()
│   │
│   └── stream/                          # ── Stream ciphers ──
│       └── rc4.py                       #   encrypt(), decrypt()
│
├── menu/                                # Interactive I/O per algorithm
│   ├── helpers.py                       #   Shared input validators
│   ├── caesar_menu.py
│   ├── monoalphabetic_menu.py
│   ├── playfair_menu.py
│   ├── polyalphabetic_menu.py
│   ├── row_transposition_menu.py
│   ├── rail_fence_menu.py
│   └── rc4_menu.py
│
└── utils/
    └── display.py                       # Colored console output
```

## 🔐 Algorithms

### Substitution Ciphers

| Algorithm | Key | Description |
|-----------|-----|-------------|
| **Caesar** | Integer (0-25) | Shifts each letter by a fixed amount |
| **Monoalphabetic** | 26-letter alphabet | Maps each letter to a fixed substitute |
| **Playfair** | Keyword → 5×5 matrix | Encrypts letter pairs using matrix rules |
| **Polyalphabetic** | Keyword (Vigenère) | Different shift per position |

### Transposition Ciphers

| Algorithm | Key | Description |
|-----------|-----|-------------|
| **Row Transposition** | Keyword | Rearranges columns by key order |
| **Rail Fence** | Integer (≥2) | Writes text in zigzag, reads by row |

### Stream Ciphers

| Algorithm | Key | Description |
|-----------|-----|-------------|
| **RC4** | String key | Generates keystream via KSA + PRGA |

## 📖 Usage

```python
from ciphers import caesar, playfair, rc4

# Caesar
caesar.encrypt("HELLO", 3)          # "KHOOR"
caesar.decrypt("KHOOR", 3)          # "HELLO"
caesar.brute_force("KHOOR")         # all 26 shifts

# Playfair
playfair.encrypt("HELLO", "MONARCHY")
playfair.show_matrix("MONARCHY")     # pretty-print 5×5 matrix

# RC4
enc = rc4.encrypt("Hello", "SECRET") # hex string
rc4.decrypt(enc, "SECRET")           # "Hello"
```

## ⚙️ Requirements

- Python 3.6+
- No external packages
