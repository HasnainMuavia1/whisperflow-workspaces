def swap(a, b):
    """Return the two numbers in swapped order.

    Args:
        a (int|float): First number.
        b (int|float): Second number.

    Returns:
        tuple: (b, a) swapped values.
    """
    return b, a


def _read_number(prompt):
    while True:
        try:
            value = input(prompt)
            # Try integer first, then float
            if '.' in value:
                return float(value)
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


if __name__ == "__main__":
    a = _read_number("Enter the first number: ")
    b = _read_number("Enter the second number: ")
    swapped_a, swapped_b = swap(a, b)
    print(f"Swapped numbers: {swapped_a} {swapped_b}")
