n = int(input("Enter a number: "))
num = 0

while n > 0:
    digit = n%10
    num = num * 10 + digit
    n = n//10

print(f"The reverse of {n} is: {num}")