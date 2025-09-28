"""
AutoPy - Secure Password Generator
Author: Mohamed Solaiman
Description: Generates cryptographically secure random passwords
with configurable length and character types. Uses the secrets
module for true randomness (not random).
"""


import argparse
import string
import secrets


SPECIAL_SYMBOLS = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+']
DIGITS = [str(n) for n in range(10)]
LOWER_CHARS = string.ascii_lowercase
UPPER_CHARS = string.ascii_uppercase


def fisher_yates_shuffle(chars):
    """
    Fisher-Yates shuffle using secrets.choice() for
    cryptographically secure randomization.
    """
    count = len(chars)
    for i in range(count - 1, 0, -1):
        j = secrets.choice(range(0, i + 1))
        chars[i], chars[j] = chars[j], chars[i]
    return ''.join(chars)


def build_password(length, exclude_dupes=False):
    """
    Generate a secure password of the specified length.

    Guarantees at least one symbol, one digit, one lowercase,
    and one uppercase character.
    """
    pwd = ''

    # Ensure at least one of each character type
    pwd += secrets.choice(SPECIAL_SYMBOLS)
    pwd += secrets.choice(DIGITS)
    pwd += secrets.choice(LOWER_CHARS)
    pwd += secrets.choice(UPPER_CHARS)

    # Fill remaining length
    while len(pwd) < length:
        all_chars = SPECIAL_SYMBOLS + DIGITS + list(LOWER_CHARS + UPPER_CHARS)
        picked = secrets.choice(all_chars)

        if exclude_dupes:
            if picked not in pwd:
                pwd += picked
        else:
            pwd += picked

    # Shuffle to avoid predictable positions
    pwd = fisher_yates_shuffle(list(pwd))
    return pwd


def main(cli_args):
    """Entry point: parse args and generate the password."""
    length = cli_args.length
    password = build_password(length, exclude_dupes=cli_args.excludeduplicates)
    print(f'[AutoPy] Generated password: {password}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description="[AutoPy] Secure Password Generator"
    )
    parser.add_argument(
        '-l', '--length',
        help='Password length (min 6, default 6)',
        metavar='',
        default=6,
        type=int
    )
    parser.add_argument(
        '-ed', '--excludeduplicates',
        action='store_true',
        help='Exclude duplicate characters from the password'
    )
    args = parser.parse_args()
    main(args)
