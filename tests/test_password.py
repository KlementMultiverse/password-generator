"""Tests for Password Generator.

Run with: pytest tests/test_password.py -v
"""

import string
import pytest
import sys
sys.path.insert(0, 'src')

from password import generate_password, MIN_LENGTH, MAX_LENGTH, DEFAULT_LENGTH


# ============================================================
# TEST: LENGTH
# ============================================================
class TestLength:
    """Tests for password length."""

    def test_default_length(self):
        """Default password should be 16 characters."""
        password = generate_password()
        assert len(password) == DEFAULT_LENGTH
        assert len(password) == 16

    def test_custom_length(self):
        """Password should match requested length."""
        for length in [12, 16, 20, 24, 32, 64, 100, 128]:
            password = generate_password(length)
            assert len(password) == length

    def test_minimum_length(self):
        """Minimum allowed length is 12."""
        password = generate_password(MIN_LENGTH)
        assert len(password) == 12

    def test_maximum_length(self):
        """Maximum allowed length is 128."""
        password = generate_password(MAX_LENGTH)
        assert len(password) == 128


# ============================================================
# TEST: VALIDATION ERRORS
# ============================================================
class TestValidation:
    """Tests for input validation."""

    def test_below_minimum_raises_error(self):
        """Length below 12 should raise ValueError."""
        with pytest.raises(ValueError, match="at least"):
            generate_password(11)

    def test_zero_length_raises_error(self):
        """Zero length should raise ValueError."""
        with pytest.raises(ValueError, match="at least"):
            generate_password(0)

    def test_negative_length_raises_error(self):
        """Negative length should raise ValueError."""
        with pytest.raises(ValueError, match="at least"):
            generate_password(-5)

    def test_above_maximum_raises_error(self):
        """Length above 128 should raise ValueError."""
        with pytest.raises(ValueError, match="at most"):
            generate_password(129)

    def test_way_above_maximum_raises_error(self):
        """Very large length should raise ValueError."""
        with pytest.raises(ValueError, match="at most"):
            generate_password(1000)


# ============================================================
# TEST: CHARACTER TYPES (GUARANTEES)
# ============================================================
class TestCharacterTypes:
    """Tests for guaranteed character types."""

    def test_contains_uppercase(self):
        """Password must contain at least one uppercase letter."""
        for _ in range(100):  # Run multiple times for randomness
            password = generate_password()
            has_upper = any(c in string.ascii_uppercase for c in password)
            assert has_upper, f"Password missing uppercase: {password}"

    def test_contains_lowercase(self):
        """Password must contain at least one lowercase letter."""
        for _ in range(100):
            password = generate_password()
            has_lower = any(c in string.ascii_lowercase for c in password)
            assert has_lower, f"Password missing lowercase: {password}"

    def test_contains_digit(self):
        """Password must contain at least one digit."""
        for _ in range(100):
            password = generate_password()
            has_digit = any(c in string.digits for c in password)
            assert has_digit, f"Password missing digit: {password}"

    def test_contains_symbol(self):
        """Password must contain at least one symbol."""
        for _ in range(100):
            password = generate_password()
            has_symbol = any(c in string.punctuation for c in password)
            assert has_symbol, f"Password missing symbol: {password}"

    def test_all_types_in_minimum_length(self):
        """Even minimum length (12) must contain all 4 types."""
        for _ in range(100):
            password = generate_password(12)
            has_upper = any(c in string.ascii_uppercase for c in password)
            has_lower = any(c in string.ascii_lowercase for c in password)
            has_digit = any(c in string.digits for c in password)
            has_symbol = any(c in string.punctuation for c in password)
            assert all([has_upper, has_lower, has_digit, has_symbol]), \
                f"Min length password missing type: {password}"


# ============================================================
# TEST: FIRST CHARACTER
# ============================================================
class TestFirstCharacter:
    """Tests for first character rule."""

    def test_first_char_not_symbol(self):
        """First character must not be a symbol."""
        for _ in range(100):
            password = generate_password()
            first_char = password[0]
            is_symbol = first_char in string.punctuation
            assert not is_symbol, f"Password starts with symbol: {password}"

    def test_first_char_is_alphanumeric(self):
        """First character must be letter or digit."""
        for _ in range(100):
            password = generate_password()
            first_char = password[0]
            is_valid = (first_char in string.ascii_letters or
                       first_char in string.digits)
            assert is_valid, f"Invalid first char: {password}"


# ============================================================
# TEST: RANDOMNESS
# ============================================================
class TestRandomness:
    """Tests for password randomness."""

    def test_passwords_are_unique(self):
        """Generated passwords should be unique."""
        passwords = set()
        for _ in range(100):
            password = generate_password()
            passwords.add(password)
        # With 16 chars from large pool, all 100 should be unique
        assert len(passwords) == 100, "Passwords are not unique"

    def test_randomness_distribution(self):
        """Character types should be reasonably distributed."""
        # Generate many passwords and count character types
        all_chars = ""
        for _ in range(100):
            all_chars += generate_password()

        upper_count = sum(1 for c in all_chars if c in string.ascii_uppercase)
        lower_count = sum(1 for c in all_chars if c in string.ascii_lowercase)
        digit_count = sum(1 for c in all_chars if c in string.digits)
        symbol_count = sum(1 for c in all_chars if c in string.punctuation)

        # Each type should have at least 10% representation
        total = len(all_chars)
        assert upper_count > total * 0.10, "Too few uppercase"
        assert lower_count > total * 0.10, "Too few lowercase"
        assert digit_count > total * 0.10, "Too few digits"
        assert symbol_count > total * 0.10, "Too few symbols"


# ============================================================
# TEST: EDGE CASES
# ============================================================
class TestEdgeCases:
    """Tests for edge cases."""

    def test_only_valid_characters(self):
        """Password should only contain valid characters."""
        valid_chars = (string.ascii_uppercase +
                      string.ascii_lowercase +
                      string.digits +
                      string.punctuation)
        for _ in range(100):
            password = generate_password()
            for char in password:
                assert char in valid_chars, f"Invalid char '{char}' in {password}"

    def test_no_spaces(self):
        """Password should not contain spaces."""
        for _ in range(100):
            password = generate_password()
            assert " " not in password, f"Password contains space: {password}"

    def test_no_newlines(self):
        """Password should not contain newlines."""
        for _ in range(100):
            password = generate_password()
            assert "\n" not in password, f"Password contains newline: {password}"
            assert "\r" not in password, f"Password contains carriage return: {password}"

    def test_consistent_return_type(self):
        """Function should always return a string."""
        for length in [12, 16, 20, 50, 100, 128]:
            password = generate_password(length)
            assert isinstance(password, str), f"Return type is not str: {type(password)}"
