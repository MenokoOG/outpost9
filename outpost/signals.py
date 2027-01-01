"""Decode messages and check call signs."""
import re

LETTERS = 26
CALL_SIGN = re.compile(r"[A-Z]{2}-\d+")


def _shift_letter(letter, amount):
    if not (letter.isascii() and letter.isalpha()):
        return letter
    start = ord("A") if letter.isupper() else ord("a")
    return chr((ord(letter) - start + amount) % LETTERS + start)


def shift(text, amount):
    """Move each letter along the alphabet, wrapping round at the end."""
    return "".join(_shift_letter(letter, amount) for letter in text)


def crack(secret, known_word):
    """Try all 26 shifts and return (shift, message) for the one that fits."""
    for amount in range(LETTERS):
        guess = shift(secret, amount)
        if known_word in guess.lower():
            return amount, guess
    return None


def valid_call_sign(sign):
    """Two capital letters, a dash, then digits: RV-07."""
    return CALL_SIGN.fullmatch(sign) is not None