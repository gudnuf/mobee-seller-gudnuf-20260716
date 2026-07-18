def count_vowels(s: str) -> dict[str, int]:
    counts = {v: 0 for v in "aeiou"}
    for ch in s.lower():
        if ch in counts:
            counts[ch] += 1
    return counts


def test_mixed_sentence():
    assert count_vowels("The quick brown fox") == {
        "a": 0,
        "e": 1,
        "i": 1,
        "o": 2,
        "u": 1,
    }


def test_all_consonants():
    assert count_vowels("rhythm crypt") == {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}


def test_uppercase_input():
    assert count_vowels("AEIOU") == {"a": 1, "e": 1, "i": 1, "o": 1, "u": 1}


def test_empty_string():
    assert count_vowels("") == {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
