def print_pattern(n: int) -> None:
    """Print the first n lines of a descending asterisk pattern."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    for i in range(n, 0, -1):
        print("*" * i)


if __name__ == "__main__":
    n = int(input("Enter number of lines n: "))
    print_pattern(n)
