def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer.

    Handles subtractive notation (IV, IX, XL, XC, CD, CM).
    Raises ValueError on any invalid character or empty input.
    """
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    if not s:
        raise ValueError("empty Roman numeral")
    total = 0
    prev = 0
    for ch in reversed(s):
        if ch not in values:
            raise ValueError(f"invalid Roman numeral character: {ch!r}")
        curr = values[ch]
        if curr < prev:
            total -= curr
        else:
            total += curr
            prev = curr
    return total


import pytest


def test_basic_additive():
    assert roman_to_int("VIII") == 8


def test_subtractive():
    assert roman_to_int("IV") == 4


def test_large_mixed():
    assert roman_to_int("MCMXCIV") == 1994


def test_single_symbol():
    assert roman_to_int("L") == 50


def test_invalid_character():
    with pytest.raises(ValueError):
        roman_to_int("IIA")


def test_empty_string():
    with pytest.raises(ValueError):
        roman_to_int("")
