def is_palindrome(s: str) -> bool:
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


def test_plain_palindrome():
    assert is_palindrome("racecar") is True


def test_mixed_case_punctuated_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_non_palindrome():
    assert is_palindrome("hello") is False


def test_empty_string():
    assert is_palindrome("") is True
