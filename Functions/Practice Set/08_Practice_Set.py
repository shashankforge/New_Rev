def print_multiplication_table(n: int) -> None:
    """Print the multiplication table of n from 1 to 10."""
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


if __name__ == "__main__":
    n = int(input("Enter a number n: "))
    print_multiplication_table(n)
