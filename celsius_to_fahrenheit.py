def celsius_to_fahrenheit(c):
    """Convert a temperature from degrees Celsius to degrees Fahrenheit.

    >>> celsius_to_fahrenheit(0)
    32.0
    >>> celsius_to_fahrenheit(100)
    212.0
    """
    return c * 9 / 5 + 32


if __name__ == "__main__":
    import doctest

    doctest.testmod()
