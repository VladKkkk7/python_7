def largest(a, b):
    """
    Returns the largest number of two numbers.

    Parameters:
        a: first number
        b: second number

    Returns:
        the larger of a and b
    """
    if a >= b:
        return a
    return b


print(largest(5, 12))
print(largest.__doc__)