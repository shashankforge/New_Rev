n = int(input("Enter a number: "))

number = n
n = abs(n)
count = 1 if n == 0 else 0

while n > 0:
    n = n//10
    count += 1

print(f"The number of digits in {number} are: {count}")