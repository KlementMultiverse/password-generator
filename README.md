# Password Generator

A secure, command-line password generator built with Python.

## Features

- Generates cryptographically secure random passwords using Python's `secrets` module
- Guarantees at least one character from each type: uppercase, lowercase, digit, symbol
- First character is always a letter or digit (never a symbol) for maximum compatibility
- Configurable password length (12-128 characters)
- Generate multiple passwords at once

## Installation

```bash
git clone https://github.com/KlementMultiverse/password-generator.git
cd password-generator
```

No external dependencies required - uses Python standard library only.

## Usage

```bash
# Generate a 16-character password (default)
python3 src/password.py

# Generate a 24-character password
python3 src/password.py -l 24

# Generate 5 passwords at once
python3 src/password.py -c 5

# Generate 5 passwords of 20 characters each
python3 src/password.py -l 20 -c 5

# Show help
python3 src/password.py -h
```

## Example Output

```
$ python3 src/password.py -c 3
Km7#xPq2@nL5vR8!
9bT$wNx3&mK7pQ2@
Hj5!rYt8#kL2mP6$
```

## Password Rules

| Rule | Value |
|------|-------|
| Minimum length | 12 characters |
| Maximum length | 128 characters |
| Default length | 16 characters |
| Contains uppercase | Always (A-Z) |
| Contains lowercase | Always (a-z) |
| Contains digit | Always (0-9) |
| Contains symbol | Always (!@#$%...) |
| First character | Letter or digit only |

## Project Structure

```
password-generator/
├── src/
│   └── password.py       # Main password generator
├── tests/
│   └── test_password.py  # Unit tests
└── README.md
```

## Running Tests

```bash
pip install pytest
pytest tests/test_password.py -v
```

## Security

- Uses `secrets` module (cryptographically secure random)
- No seed-based randomness (unpredictable)
- Follows NIST password guidelines (length over complexity)

## License

MIT License
