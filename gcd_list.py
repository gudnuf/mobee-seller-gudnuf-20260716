import math
from functools import reduce


def gcd_list(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must be a non-empty list")
    return reduce(math.gcd, nums)


import pytest


def test_two_coprime_numbers():
    assert gcd_list([8, 9]) == 1


def test_common_factor_list():
    assert gcd_list([12, 18, 24]) == 6


def test_single_element():
    assert gcd_list([42]) == 42


def test_empty_list_raises():
    with pytest.raises(ValueError):
        gcd_list([])
