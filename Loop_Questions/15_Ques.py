n = int(input("Enter a number: "))

a = 0
b = 1

if n <= 0:
    print("The entered number is negative")

else:
    for i in range(n):
        print(a)
        a, b = b, a + b
    
print(f"Sum of the Fibonacci serie: {a}")