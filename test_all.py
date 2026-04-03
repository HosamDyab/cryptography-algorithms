"""Quick verification test for all cipher algorithms."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ciphers import caesar, monoalphabetic, playfair, polyalphabetic
from ciphers import row_transposition, rail_fence, rc4

passed = 0
failed = 0


def test(name, expected, actual):
    global passed, failed
    if expected == actual:
        print(f"  PASS: {name}")
        passed += 1
    else:
        print(f"  FAIL: {name} -> expected '{expected}', got '{actual}'")
        failed += 1


print("=" * 50)
print("Testing all cipher algorithms")
print("=" * 50)

# 1. Caesar
print("\n1. Caesar Cipher")
enc = caesar.encrypt("HELLO", 3)
dec = caesar.decrypt(enc, 3)
print(f"   HELLO -> encrypt(3) -> {enc} -> decrypt(3) -> {dec}")
test("Caesar encrypt", "KHOOR", enc)
test("Caesar roundtrip", "HELLO", dec)

# 2. Monoalphabetic
print("\n2. Monoalphabetic Cipher")
key = "QWERTYUIOPASDFGHJKLZXCVBNM"
enc = monoalphabetic.encrypt("HELLO", key)
dec = monoalphabetic.decrypt(enc, key)
print(f"   HELLO -> encrypt -> {enc} -> decrypt -> {dec}")
test("Monoalphabetic roundtrip", "HELLO", dec)

# 3. Playfair
print("\n3. Playfair Cipher")
enc = playfair.encrypt("HELLO", "MONARCHY")
dec = playfair.decrypt(enc, "MONARCHY")
print(f"   HELLO -> encrypt -> {enc} -> decrypt -> {dec}")
test("Playfair roundtrip", enc, playfair.encrypt(dec, "MONARCHY"))

# 4. Polyalphabetic (Vigenère)
print("\n4. Polyalphabetic (Vigenere) Cipher")
enc = polyalphabetic.encrypt("HELLO", "KEY")
dec = polyalphabetic.decrypt(enc, "KEY")
print(f"   HELLO -> encrypt(KEY) -> {enc} -> decrypt(KEY) -> {dec}")
test("Vigenere roundtrip", "HELLO", dec)

# 5. Row Transposition
print("\n5. Row Transposition Cipher")
enc = row_transposition.encrypt("HELLO WORLD", "HACK")
dec = row_transposition.decrypt(enc, "HACK")
print(f"   HELLOWORLD -> encrypt(HACK) -> {enc} -> decrypt(HACK) -> {dec}")
test("Row Transposition roundtrip", True, dec.startswith("HELLOWORLD"))

# 6. Rail Fence
print("\n6. Rail Fence Cipher")
enc = rail_fence.encrypt("HELLO WORLD", 3)
dec = rail_fence.decrypt(enc, 3)
print(f"   HELLO WORLD -> encrypt(3) -> {enc} -> decrypt(3) -> {dec}")
test("Rail Fence roundtrip", "HELLO WORLD", dec)

# 7. RC4
print("\n7. RC4 Stream Cipher")
enc = rc4.encrypt("Hello", "SECRET")
dec = rc4.decrypt(enc, "SECRET")
print(f"   Hello -> encrypt(SECRET) -> {enc} -> decrypt(SECRET) -> {dec}")
test("RC4 roundtrip", "Hello", dec)

print("\n" + "=" * 50)
print(f"Results: {passed} passed, {failed} failed")
print("=" * 50)
