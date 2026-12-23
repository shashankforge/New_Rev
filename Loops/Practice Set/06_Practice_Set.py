n = int(input("Enter the number: "))

product = 1
for i in range(1, n):
    product = product * i
    print(f"The factorial of {n} is {product}")