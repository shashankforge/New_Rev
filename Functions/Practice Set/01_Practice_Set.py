def greatest_of_three(a: float, b: float, c: float) -> float:
    """Return the greatest of three numbers."""
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


if __name__ == "__main__":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))
    print(f"The greatest number is: {greatest_of_three(num1, num2, num3)}")
