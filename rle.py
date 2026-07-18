def rle_encode(s: str) -> str:
    if not s:
        return ""
    result = []
    prev = s[0]
    count = 1
    for ch in s[1:]:
        if ch == prev:
            count += 1
        else:
            result.append(f"{prev}{count}")
            prev = ch
            count = 1
    result.append(f"{prev}{count}")
    return "".join(result)


def rle_decode(s: str) -> str:
    result = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        i += 1
        j = i
        while j < n and s[j].isdigit():
            j += 1
        digits = s[i:j]
        if not digits:
            raise ValueError(f"missing count for {ch!r} at position {i - 1}")
        count = int(digits)
        if count == 0:
            raise ValueError(f"zero count for {ch!r} at position {i - 1}")
        result.append(ch * count)
        i = j
    return "".join(result)


# --- tests ---

import pytest


def test_basic_roundtrip():
    assert rle_encode("aaabcc") == "a3b1c2"
    assert rle_decode("a3b1c2") == "aaabcc"


def test_single_characters():
    assert rle_encode("abc") == "a1b1c1"
    assert rle_decode("a1b1c1") == "abc"


def test_long_runs_multidigit():
    s = "a" * 12 + "b" * 105
    encoded = rle_encode(s)
    assert encoded == "a12b105"
    assert rle_decode(encoded) == s


def test_empty_roundtrip():
    assert rle_encode("") == ""
    assert rle_decode("") == ""


@pytest.mark.parametrize("bad", ["a", "a0", "axb2", "3a", "a12b"])
def test_malformed_decode_raises(bad):
    with pytest.raises(ValueError):
        rle_decode(bad)
