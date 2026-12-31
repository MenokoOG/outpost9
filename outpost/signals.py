"""Decode messages and check call signs."""


def shift(text, amount):
    """Move each letter along the alphabet, wrapping round at the end."""
    result = ""
    for letter in text:
        if letter.isalpha() and letter.isascii():
            start = ord("A") if letter.isupper() else ord("a")
            letter = chr((ord(letter) - start + amount) % 26 + start)
        result += letter
    return result


def crack(secret, known_word):
    """Try all 26 shifts and return (shift, message) for the one that fits."""
    for amount in range(26):
        guess = shift(secret, amount)
        if known_word in guess.lower():
            return amount, guess
    return None


def valid_call_sign(sign):
    """Two capital letters, a dash, then digits: RV-07."""
    prefix, dash, number = sign.partition("-")
    return len(prefix) == 2 and prefix.isalpha() and prefix.isupper() and dash == "-" and number.isdigit()


if __name__ == "__main__":
    secret = "Khoor Rxwsrvw 9. Vwrup duulyhv lq 3 vrov."
    print(crack(secret, "storm"))
    for sign in ["RV-07", "rv-07", "R7", "DR-x"]:
        print(sign, valid_call_sign(sign))