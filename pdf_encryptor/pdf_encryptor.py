"""
AutoPy - PDF Encryptor
Author: Mohamed Solaiman
Description: Encrypts or decrypts PDF files using AES-256 encryption
via pyAesCrypt. Supports command-line arguments for ease of use.
"""


import argparse
import getpass
import pyAesCrypt
import os
import sys


BUFFER_SIZE = 64 * 1024


def parse_cli_args():
    """Set up and parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="[AutoPy] Encrypt and decrypt PDF files with AES-256"
    )
    parser.add_argument('-e', '--encrypt', dest='encrypt', type=str,
                        nargs=1, metavar='filename', help='Encrypt a file')
    parser.add_argument('-d', '--decrypt', dest='decrypt', type=str,
                        nargs=1, metavar='filename', help='Decrypt a file')
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit()
    return args


def verify_file_exists(filepath):
    """Ensure the specified file exists before processing."""
    if not os.path.exists(filepath):
        print(f"[AutoPy] Error: '{filepath}' does not exist.")
        sys.exit(1)


def secure_encrypt(filepath, passphrase):
    """Encrypt a file using AES-256."""
    pyAesCrypt.encryptFile(filepath, f"{filepath}.aes", passphrase, BUFFER_SIZE)


def secure_decrypt(filepath, passphrase):
    """Decrypt an AES-256 encrypted file."""
    output_path = filepath.replace(".aes", "")
    try:
        pyAesCrypt.decryptFile(filepath, output_path, passphrase, BUFFER_SIZE)
    except ValueError:
        print("[AutoPy] Wrong password or file is corrupted.")
        sys.exit(1)


if __name__ == '__main__':
    args = parse_cli_args()

    if args.encrypt:
        src_file = args.encrypt[0]
        verify_file_exists(src_file)
        pwd = getpass.getpass("[AutoPy] Enter encryption password: ")
        secure_encrypt(src_file, pwd)
        print(f"[AutoPy] {src_file} has been encrypted successfully.")

    elif args.decrypt:
        enc_file = args.decrypt[0]
        verify_file_exists(enc_file)
        pwd = getpass.getpass("[AutoPy] Enter decryption password: ")
        secure_decrypt(enc_file, pwd)
        print(f"[AutoPy] {enc_file} has been decrypted successfully.")
