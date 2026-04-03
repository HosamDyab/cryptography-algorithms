# Documentation — Overview

> **All algorithms implemented from scratch in Python — zero external libraries.**

## Algorithms

| # | Algorithm | Category | Doc File |
|---|-----------|----------|----------|
| 1 | Caesar Cipher | Substitution | [caesar.md](caesar.md) |
| 2 | Monoalphabetic Cipher | Substitution | [monoalphabetic.md](monoalphabetic.md) |
| 3 | Playfair Cipher | Substitution | [playfair.md](playfair.md) |
| 4 | Polyalphabetic (Vigenère) | Substitution | [polyalphabetic.md](polyalphabetic.md) |
| 5 | Row Transposition | Transposition | [row_transposition.md](row_transposition.md) |
| 6 | Rail Fence | Transposition | [rail_fence.md](rail_fence.md) |
| 7 | RC4 Stream Cipher | Stream | [rc4.md](rc4.md) |

## How to Run

```bash
python main.py        # Interactive menu
python examples.py    # Quick demo of all algorithms
python test_all.py    # Automated tests
```

## Project Structure

```
Computer Security/
├── main.py                         # Interactive menu
├── examples.py                     # Demo all algorithms
├── test_all.py                     # Automated tests
├── docs/                           # ← Documentation (this folder)
│   ├── README.md                   # Overview (this file)
│   ├── caesar.md
│   ├── monoalphabetic.md
│   ├── playfair.md
│   ├── polyalphabetic.md
│   ├── row_transposition.md
│   ├── rail_fence.md
│   ├── rc4.md
│   └── comparison.md
├── ciphers/
│   ├── substitution/               # Caesar, Monoalphabetic, Playfair, Vigenère
│   ├── transposition/              # Row Transposition, Rail Fence
│   └── stream/                     # RC4
├── menu/                           # Interactive I/O per algorithm
└── utils/                          # Colored console output
```

## Algorithm Comparison

See [comparison.md](comparison.md) for a full side-by-side comparison of all algorithms.

## Using in Your Own Code

```python
from ciphers import caesar, playfair, rc4

caesar.encrypt("HELLO", 3)            # "KHOOR"
playfair.encrypt("HELLO", "MONARCHY") # encrypted text
rc4.encrypt("Hello", "SECRET")        # hex string
```
