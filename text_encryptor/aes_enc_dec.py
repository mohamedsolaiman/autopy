"""
AutoPy - AES Text Encryptor / Decryptor
Author: Mohamed Solaiman
Description: Encrypts and decrypts text messages using AES-256-CBC
encryption. Password must be 8-32 characters. Part of my security
tools built while studying Python automation.
"""

import sys
import base64
import math

try:
    from Crypto.Cipher import AES
except ImportError:
    print("[AutoPy] Error: pycrypto module is required.")
    print("        Run: pip install pycrypto")
    sys.exit(1)

PADDING_CHAR = "S"
IV_VECTOR = "SOLAIMAN2025PYTH"


def get_passphrase():
    """Prompt the user for a valid encryption passphrase."""
    passphrase = input("[AutoPy] Enter password (8-32 characters, no spaces): ")
    while len(passphrase.strip()) < 8 or len(passphrase.strip()) > 32 or ' ' in passphrase:
        if ' ' in passphrase:
            print("[AutoPy] Spaces are not allowed in the password!")
        else:
            print("[AutoPy] Password must be 8-32 characters. Try again!")
        passphrase = input("[AutoPy] Enter password (8-32 characters, no spaces): ")

    # Pad to a multiple of 8 if needed
    while len(passphrase) % 8 != 0:
        passphrase += PADDING_CHAR
    return passphrase


def aes_encrypt(cleartext, key):
    """Encrypt a plaintext string using AES-256-CBC."""
    if len(key) < 8 or len(key) % 8 != 0:
        print("[AutoPy] Password error. Exiting.")
        sys.exit(1)

    cipher = AES.new(key, AES.MODE_CBC, IV_VECTOR)
    # Pad cleartext to a multiple of 16 bytes
    padded_len = 16 * math.ceil(len(cleartext) / 16)
    padded_text = cleartext.rjust(padded_len)
    raw_cipher = cipher.encrypt(padded_text)
    return base64.b64encode(raw_cipher).decode('utf-8')


def aes_decrypt(ciphertext, key):
    """Decrypt an AES-256-CBC encrypted string."""
    if len(key) < 8 or len(key) % 8 != 0:
        print("[AutoPy] Password error. Exiting.")
        sys.exit(1)

    cipher = AES.new(key, AES.MODE_CBC, IV_VECTOR)
    raw_cipher = base64.b64decode(ciphertext)
    decrypted = cipher.decrypt(raw_cipher)
    return decrypted.decode('utf-8').strip()


if __name__ == "__main__":
    action = ""
    while action not in "ed":
        action = input("[AutoPy] Encrypt or Decrypt? (e/d): ").strip().lower()
        if len(action) != 1:
            action = ""

    secret_key = get_passphrase()

    if action == "e":
        print("[AutoPy] NOTE: If you forget this password, decryption will fail!")
        plaintext = input("[AutoPy] Enter message to encrypt: ")
        encrypted = aes_encrypt(plaintext, secret_key)
        print(f"[AutoPy] Encrypted message: {encrypted}")
    else:
        ciphertext = input("[AutoPy] Enter encrypted message: ")
        decrypted = aes_decrypt(ciphertext, secret_key)
        print(f"[AutoPy] Decrypted message: {decrypted}")
