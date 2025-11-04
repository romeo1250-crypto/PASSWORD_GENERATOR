#!/usr/bin/env python3
"""
Simple secure password generator.
Prompts for password length and how many passwords to generate.
Uses the `secrets` module for cryptographically secure randomness.

prompts for how many characters each password should have,
optionally how many passwords to create,
uses secrets (not random) and combines letters, digits and symbols,
validates input so the user doesn't crash it by typing nonsense.
"""

import string
from secrets import choice

def get_positive_int(prompt, default=None, max_value=2000):
    while True:
        try:
            s = input(prompt).strip()
            if s == "" and default is not None:
                return default
            n = int(s)
            if n <= 0:
                print("Please enter a number greater than 0.")
                continue
            if n > max_value:
                print(f"That's too large (max {max_value}). Pick a smaller number.")
                continue
            return n
        except ValueError:
            print("Not a valid integer. Try again.")

def generate_password(length, pool):
    return ''.join(choice(pool) for _ in range(length))

def main():
    print("=== Secure Password Generator ===")
    length = get_positive_int("Enter password length (number of characters): ")
    count = get_positive_int("How many passwords to generate (press Enter for 1): ", default=1)

    # Character pool: letters (upper+lower), digits, and punctuation/symbols
    pool = string.ascii_letters + string.digits + string.punctuation

    print("\nGenerated password(s):")
    for i in range(1, count + 1):
        pw = generate_password(length, pool)
        print(f"{i:2d}: {pw}")

if __name__ == "__main__":
    main()
