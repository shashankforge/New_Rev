n = int(input("Enter a number: "))
num = abs(n)

largest = 0

while num > 0:
    digit = num%10
    if digit > largest:
        largest = digit
    num = num//10
    
print(f"Largerst digit in {n} is: {largest}")