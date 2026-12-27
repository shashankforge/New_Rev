def sum_natural_numbers(n: int) -> int:
    """Return the sum of the first n natural numbers using recursion."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    return n + sum_natural_numbers(n - 1)


if __name__ == "__main__":
    n = int(input("Enter a non-negative integer n: "))
    print(f"The sum of first {n} natural numbers is: {sum_natural_numbers(n)}")
