#!/usr/bin/env python3
"""Generate random passwords: letters and digits, ending in a symbol."""

import argparse
import secrets
import string

ALPHABET = string.ascii_letters + string.digits
SYMBOLS = "!@#$%^&*?"


def generate(length=21, symbols="!"):
    """Return a password of `length` characters, the last one from `symbols`."""
    while True:
        body = "".join(secrets.choice(ALPHABET) for _ in range(length - 1))
        # Retry until there is at least one lowercase, uppercase and digit
        if (any(c.islower() for c in body)
                and any(c.isupper() for c in body)
                and any(c.isdigit() for c in body)):
            return body + secrets.choice(symbols)


def main():
    parser = argparse.ArgumentParser(description="Random password generator")
    parser.add_argument("-l", "--length", type=int, default=21,
                        help="total length (default: 21, minimum: 4)")
    parser.add_argument("-n", "--count", type=int, default=1,
                        help="how many passwords (default: 1)")
    parser.add_argument("-r", "--random-symbol", action="store_true",
                        help=f"end with any of {SYMBOLS} instead of just !")
    args = parser.parse_args()

    if args.length < 4:
        parser.error("length must be at least 4")

    symbols = SYMBOLS if args.random_symbol else "!"
    for _ in range(args.count):
        print(generate(args.length, symbols))


if __name__ == "__main__":
    main()
