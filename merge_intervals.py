def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge all overlapping intervals and return them sorted by start.

    Touching intervals (end == next start) are treated as overlapping.
    """
    if not intervals:
        return []

    ordered = sorted(intervals, key=lambda pair: pair[0])
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:  # overlapping or touching
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def test_overlapping():
    assert merge_intervals([(1, 4), (2, 5)]) == [(1, 5)]


def test_touching():
    assert merge_intervals([(1, 3), (3, 6)]) == [(1, 6)]


def test_disjoint():
    assert merge_intervals([(1, 2), (5, 7)]) == [(1, 2), (5, 7)]


def test_nested():
    assert merge_intervals([(1, 10), (3, 5)]) == [(1, 10)]


def test_empty():
    assert merge_intervals([]) == []


def test_single():
    assert merge_intervals([(4, 8)]) == [(4, 8)]
