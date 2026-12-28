def collect_unique_numbers(count: int = 8) -> set[int]:
    """Read `count` integers from standard input and return the unique values."""
    unique_numbers: set[int] = set()
    for i in range(1, count + 1):
        num = int(input(f"Enter number {i}: "))
        unique_numbers.add(num)
    return unique_numbers


if __name__ == "__main__":
    numbers = collect_unique_numbers(8)
    print("Unique numbers:", sorted(numbers))
