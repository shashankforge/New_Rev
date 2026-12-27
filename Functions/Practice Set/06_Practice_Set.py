def inches_to_cm(inches: float) -> float:
    """Convert length from inches to centimeters."""
    return inches * 2.54


if __name__ == "__main__":
    inches = float(input("Enter length in inches: "))
    cm = inches_to_cm(inches)
    print(f"{inches} inches is equal to {cm:.2f} cm")
