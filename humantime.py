#!/usr/bin/env python3
"""Convert a duration in seconds into a human-readable string.

Usage:
    python3 humantime.py <seconds>   # non-negative integer
    python3 humantime.py --test      # run built-in unit tests
"""

import sys
import unittest


def format_duration(seconds):
    """Return a human-readable string for a non-negative integer number of seconds.

    Uses units d, h, m, s, omitting zero units. Returns "0s" for 0.
    """
    if not isinstance(seconds, int) or isinstance(seconds, bool):
        raise TypeError("seconds must be an int")
    if seconds < 0:
        raise ValueError("seconds must be non-negative")

    if seconds == 0:
        return "0s"

    units = (("d", 86400), ("h", 3600), ("m", 60), ("s", 1))
    parts = []
    remaining = seconds
    for label, size in units:
        value, remaining = divmod(remaining, size)
        if value:
            parts.append(f"{value}{label}")
    return " ".join(parts)


def parse_seconds(text):
    """Parse a CLI argument into a non-negative integer, raising ValueError otherwise."""
    text = text.strip()
    # int() accepts surrounding whitespace and signs; guard against leading '+'/'-'
    # and non-digit content so only plain non-negative integers pass.
    if not text.isdigit():
        raise ValueError(f"invalid seconds: {text!r}")
    return int(text)


def main(argv):
    if len(argv) != 2:
        print("error: usage: python3 humantime.py <seconds>", file=sys.stderr)
        return 2

    if argv[1] == "--test":
        # Delegate to unittest; return its exit status.
        runner = unittest.TextTestRunner(stream=sys.stderr, verbosity=2)
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(HumanTimeTests)
        result = runner.run(suite)
        return 0 if result.wasSuccessful() else 1

    try:
        seconds = parse_seconds(argv[1])
    except ValueError:
        print("error: <seconds> must be a non-negative integer", file=sys.stderr)
        return 2

    print(format_duration(seconds))
    return 0


class HumanTimeTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(format_duration(0), "0s")

    def test_under_a_minute(self):
        self.assertEqual(format_duration(45), "45s")

    def test_exact_minute(self):
        self.assertEqual(format_duration(60), "1m")

    def test_exact_hour(self):
        self.assertEqual(format_duration(3600), "1h")

    def test_mixed(self):
        self.assertEqual(format_duration(3661), "1h 1m 1s")

    def test_multi_day(self):
        self.assertEqual(format_duration(93784), "1d 2h 3m 4s")

    def test_invalid_negative(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

    def test_invalid_parse(self):
        for bad in ("-5", "3.5", "abc", "", "+7", "0x10"):
            with self.assertRaises(ValueError):
                parse_seconds(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
