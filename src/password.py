"""Password Generator - Generates secure random passwords."""

import argparse
import secrets
import string
import sys


# ============================================================
# CONSTANTS
# ============================================================
MIN_LENGTH: int = 12
MAX_LENGTH: int = 128
DEFAULT_LENGTH: int = 16


# ============================================================
# FUNCTIONS
# ============================================================
def generate_password(length: int = DEFAULT_LENGTH) -> str:
    """Generate a secure random password.

    Args:
        length: Password length (12-128). Default 16.

    Returns:
        Password string with upper, lower, digit, symbol.

    Raises:
        ValueError: If length is out of range.
    """
    # Validate input
    if length < MIN_LENGTH:
        raise ValueError(f"Length must be at least {MIN_LENGTH}")
    if length > MAX_LENGTH:
        raise ValueError(f"Length must be at most {MAX_LENGTH}")

    # Character sets
    chars_upper = string.ascii_uppercase
    chars_lower = string.ascii_lowercase
    chars_digits = string.digits
    chars_symbols = string.punctuation

    # Track missing types
    missing_types = {
        "upper": chars_upper,
        "lower": chars_lower,
        "digit": chars_digits,
        "symbol": chars_symbols,
    }

    # Sets for first character (no symbol)
    first_char_sets = {
        "upper": chars_upper,
        "lower": chars_lower,
        "digit": chars_digits,
    }

    password_chars = []

    for i in range(length):
        remaining_positions = length - i
        missing_count = len(missing_types)

        # Must use missing type if running out of positions
        if missing_count >= remaining_positions and missing_count > 0:
            set_name = secrets.choice(list(missing_types.keys()))
            char_set = missing_types[set_name]
        elif i == 0:
            # First char: no symbols
            set_name = secrets.choice(list(first_char_sets.keys()))
            char_set = first_char_sets[set_name]
        else:
            # Random from all
            all_sets = {"upper": chars_upper, "lower": chars_lower,
                       "digit": chars_digits, "symbol": chars_symbols}
            set_name = secrets.choice(list(all_sets.keys()))
            char_set = all_sets[set_name]

        # Pick character and add to list
        char = secrets.choice(char_set)
        password_chars.append(char)

        # Mark type as used (remove from missing)
        missing_types.pop(set_name, None)

    # Join list into string and return
    return "".join(password_chars)


# ============================================================
# MAIN
# ============================================================
def main() -> int:
    """Entry point.

    Returns:
        Exit code: 0 for success, 1 for error.
    """
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description="Generate secure random passwords"
    )
    parser.add_argument(
        "-l", "--length",
        type=int,
        default=DEFAULT_LENGTH,
        help=f"Password length ({MIN_LENGTH}-{MAX_LENGTH}). Default: {DEFAULT_LENGTH}"
    )
    parser.add_argument(
        "-c", "--count",
        type=int,
        default=1,
        help="Number of passwords to generate. Default: 1"
    )

    # Parse arguments
    args = parser.parse_args()

    # Generate and print passwords
    try:
        for _ in range(args.count):
            password = generate_password(args.length)
            print(password)
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
